from odoo import fields, models

class ResUsers(models.Model):
    _inherit = "res.users"

    property_ids = fields.One2many(
        "estate.property",
        "user_id",
        string="Propriétés",
        domain=[('state', 'in', ['new', 'offer_received', 'offer_accepted'])],
    )

class ResPartner(models.Model):
    _inherit = "res.partner"

    rental_ids = fields.One2many(
        "estate.rental",
        "partner_id",
        string="Locations",
    )