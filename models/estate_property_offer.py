from odoo import api, fields, models
from odoo.exceptions import UserError

class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Offre sur une propriété immobilière"
    _order = "price desc"  # Tri par prix décroissant

    price = fields.Float()
    status = fields.Selection(
        selection=[
            ('accepted', 'Acceptée'),
            ('refused', 'Refusée'),
        ],
        copy=False,
    )
    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        string="Acheteur",
    )
    property_id = fields.Many2one(
        "estate.property",
        required=True,
        string="Propriété",
    )

    # Champ calculé : validité de l'offre
    validity = fields.Integer(string="Validité (jours)", default=7)
    date_deadline = fields.Date(
        string="Date limite",
        compute="_compute_date_deadline",
        inverse="_inverse_date_deadline",
        store=True,
    )

    @api.depends("validity", "create_date")
    def _compute_date_deadline(self):
        for offer in self:
            if offer.create_date:
                offer.date_deadline = fields.Date.add(
                    offer.create_date.date(),
                    days=offer.validity,
                )
            else:
                offer.date_deadline = fields.Date.add(
                    fields.Date.today(),
                    days=offer.validity,
                )

    def _inverse_date_deadline(self):
        for offer in self:
            if offer.create_date and offer.date_deadline:
                offer.validity = (
                    offer.date_deadline - offer.create_date.date()
                ).days

    # Boutons
    def action_accept(self):
        for offer in self:
            if offer.property_id.state == 'sold':
                raise UserError("Cette propriété est déjà vendue.")
            other_offers = offer.property_id.offer_ids.filtered(
                lambda o: o.id != offer.id
            )
            other_offers.write({'status': 'refused'})
            offer.status = 'accepted'
            offer.property_id.selling_price = offer.price
            offer.property_id.buyer_id = offer.partner_id
            offer.property_id.state = 'offer_accepted'
        return True

    def action_refuse(self):
        for offer in self:
            if offer.status == 'accepted':
                offer.property_id.selling_price = 0
                offer.property_id.buyer_id = False
                offer.property_id.state = 'offer_received'
            offer.status = 'refused'
        return True

    # Contrainte SQL
    _sql_constraints = [
        (
            'check_offer_price',
            'CHECK(price > 0)',
            "Le prix d'une offre doit être strictement positif.",
        ),
    ]