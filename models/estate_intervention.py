from odoo import fields, models
from odoo.exceptions import UserError

class EstateIntervention(models.Model):
    _name = "estate.intervention"
    _description = "Intervention sur une propriété"
    _order = "date desc"

    name = fields.Char(
        string="Référence",
        required=True,
        copy=False,
        default="Nouvelle intervention",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.today,
    )
    intervention_type = fields.Selection(
        selection=[
            ('maintenance', 'Maintenance'),
            ('repair', 'Réparation'),
            ('inspection', 'Inspection'),
            ('renovation', 'Rénovation'),
            ('other', 'Autre'),
        ],
        string="Type",
        required=True,
    )
    property_id = fields.Many2one(
        "estate.property",
        string="Propriété",
        required=True,
    )
    description = fields.Text(string="Description")
    state = fields.Selection(
        selection=[
            ('planned', 'Planifiée'),
            ('ongoing', 'En cours'),
            ('done', 'Terminée'),
        ],
        string="Statut",
        required=True,
        default='planned',
        copy=False,
    )

    # ── Boutons ──────────────────────────────────────────────────────────
    def action_start(self):
        for intervention in self:
            if intervention.state != 'planned':
                raise UserError("Seule une intervention planifiée peut être démarrée.")
            intervention.state = 'ongoing'
        return True

    def action_done(self):
        for intervention in self:
            if intervention.state != 'ongoing':
                raise UserError(
                    "Une intervention doit être en cours avant d'être terminée."
                )
            intervention.state = 'done'
        return True