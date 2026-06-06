from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class EstateRental(models.Model):
    _name = "estate.rental"
    _description = "Location de propriété"
    _order = "date_start desc"

    partner_id = fields.Many2one(
        "res.partner",
        string="Locataire",
        required=True,
    )
    property_id = fields.Many2one(
        "estate.property",
        string="Propriété",
        required=True,
    )
    date_reservation = fields.Date(
        string="Date de réservation",
        default=fields.Date.today,
    )
    date_start = fields.Date(string="Date de début", required=True)
    date_end = fields.Date(string="Date de fin", required=True)
    duration = fields.Integer(
        string="Durée (jours)",
        compute="_compute_duration",
        store=True,
    )
    payment_frequency = fields.Selection(
        selection=[
            ('monthly', 'Mensuelle'),
            ('quarterly', 'Trimestrielle'),
            ('yearly', 'Annuelle'),
        ],
        string="Fréquence de paiement",
        required=True,
        default='monthly',
    )
    rent = fields.Float(string="Loyer", required=True)
    inventory = fields.Text(string="États des lieux")
    state = fields.Selection(
        selection=[
            ('draft', 'Brouillon'),
            ('validated', 'Validée'),
            ('ongoing', 'En cours'),
            ('cancelled', 'Annulée'),
        ],
        string="Statut",
        required=True,
        default='draft',
        copy=False,
    )

    @api.depends("date_start", "date_end")
    def _compute_duration(self):
        for rental in self:
            if rental.date_start and rental.date_end:
                delta = rental.date_end - rental.date_start
                rental.duration = delta.days
            else:
                rental.duration = 0

    # ── Boutons ──────────────────────────────────────────────────────────
    def action_validate(self):
        for rental in self:
            if rental.state != 'draft':
                raise UserError("Seule une location en brouillon peut être validée.")
            rental.state = 'validated'
            rental.property_id.availability_state = 'reserved'
        return True

    def action_start(self):
        for rental in self:
            if rental.state != 'validated':
                raise UserError("La location doit être validée avant d'être démarrée.")
            rental.state = 'ongoing'
            rental.property_id.availability_state = 'occupied'
        return True

    def action_cancel(self):
        for rental in self:
            if rental.state == 'ongoing':
                raise UserError(
                    "Une location en cours ne peut pas être annulée directement. "
                    "Veuillez d'abord la terminer."
                )
            if rental.state == 'cancelled':
                raise UserError("Cette location est déjà annulée.")
            rental.state = 'cancelled'
            rental.property_id.availability_state = 'free'
        return True

    def action_done(self):
        for rental in self:
            if rental.state != 'ongoing':
                raise UserError("Seule une location en cours peut être terminée.")
            rental.state = 'cancelled'
            rental.property_id.availability_state = 'free'
        return True

    # ── Contraintes ───────────────────────────────────────────────────────
    @api.constrains('date_start', 'date_end')
    def _check_dates(self):
        for rental in self:
            if rental.date_start and rental.date_end:
                if rental.date_end <= rental.date_start:
                    raise ValidationError(
                        "La date de fin doit être postérieure à la date de début."
                    )

    @api.constrains('property_id', 'state', 'date_start', 'date_end')
    def _check_no_overlap(self):
        for rental in self:
            if rental.state in ('cancelled',):
                continue
            overlapping = self.search([
                ('property_id', '=', rental.property_id.id),
                ('state', 'in', ['draft', 'validated', 'ongoing']),
                ('id', '!=', rental.id),
                ('date_start', '<', rental.date_end),
                ('date_end', '>', rental.date_start),
            ])
            if overlapping:
                raise ValidationError(
                    "Une autre location est déjà active sur cette propriété "
                    "pour la même période."
                )

    @api.constrains('property_id')
    def _check_property_not_sold(self):
        for rental in self:
            if rental.property_id.state in ('sold', 'cancelled'):
                raise ValidationError(
                    "Impossible de créer une location sur une propriété "
                    "vendue ou annulée."
                )

    _sql_constraints = [
        (
            'check_rent_positive',
            'CHECK(rent > 0)',
            'Le loyer doit être strictement positif.',
        ),
        (
            'check_duration_positive',
            'CHECK(duration >= 0)',
            'La durée doit être positive.',
        ),
    ]