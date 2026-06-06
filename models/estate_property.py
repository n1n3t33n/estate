from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Propriété immobilière"
    _order = "id desc"

    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(copy=False)
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(readonly=True, copy=False)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(
        selection=[
            ('north', 'Nord'),
            ('south', 'Sud'),
            ('east', 'Est'),
            ('west', 'Ouest'),
        ]
    )
    active = fields.Boolean(default=True)
    state = fields.Selection(
        selection=[
            ('new', 'Nouveau'),
            ('offer_received', 'Offre reçue'),
            ('offer_accepted', 'Offre acceptée'),
            ('sold', 'Vendu'),
            ('cancelled', 'Annulé'),
        ],
        required=True,
        copy=False,
        default='new',
    )
    availability_state = fields.Selection(
        selection=[
            ('free', 'Libre'),
            ('occupied', 'Occupée'),
            ('reserved', 'Réservée'),
        ],
        string="Disponibilité",
        default='free',
        copy=False,
    )

    # Many2one
    user_id = fields.Many2one(
        "res.users",
        string="Vendeur",
        default=lambda self: self.env.user,
    )
    buyer_id = fields.Many2one(
        "res.partner",
        string="Acheteur",
        copy=False,
    )

    # Many2many
    tag_ids = fields.Many2many(
        "estate.property.tag",
        string="Tags",
    )

    # One2many
    offer_ids = fields.One2many(
        "estate.property.offer",
        "property_id",
        string="Offres",
    )
    room_ids = fields.One2many(
        "estate.room",
        "property_id",
        string="Pièces",
    )

    # Champs calculés
    total_area = fields.Integer(
        string="Surface totale (m²)",
        compute="_compute_total_area",
    )
    best_price = fields.Float(
        string="Meilleure offre",
        compute="_compute_best_price",
    )
    offer_count = fields.Integer(
        string="Nombre d'offres",
        compute="_compute_offer_count",
    )

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for prop in self:
            prop.total_area = prop.living_area + prop.garden_area

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for prop in self:
            if prop.offer_ids:
                prop.best_price = max(prop.offer_ids.mapped("price"))
            else:
                prop.best_price = 0.0

    @api.depends("offer_ids")
    def _compute_offer_count(self):
        for prop in self:
            prop.offer_count = len(prop.offer_ids)

    # Onchange
    @api.onchange("garden")
    def _onchange_garden(self):
        if self.garden:
            self.garden_area = 10
            self.garden_orientation = 'north'
        else:
            self.garden_area = 0
            self.garden_orientation = False

    # Boutons
    def action_sold(self):
        for prop in self:
            if prop.state == 'cancelled':
                raise UserError("Une propriété annulée ne peut pas être vendue.")
            self.env['account.move'].create({
                'move_type': 'out_invoice',
                'partner_id': prop.buyer_id.id,
                'invoice_line_ids': [
                    (0, 0, {
                        'name': prop.name,
                        'quantity': 1,
                        'price_unit': prop.selling_price,
                    }),
                    (0, 0, {
                        'name': 'Frais administratifs (6%)',
                        'quantity': 1,
                        'price_unit': prop.selling_price * 0.06,
                    }),
                ],
            })
            prop.state = 'sold'
        return True

    def action_cancel(self):
        for prop in self:
            if prop.state == 'sold':
                raise UserError("Une propriété vendue ne peut pas être annulée.")
            prop.state = 'cancelled'
        return True

    def action_view_offers(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Offres',
            'res_model': 'estate.property.offer',
            'view_mode': 'list,form',
            'domain': [('property_id', '=', self.id)],
            'context': {'default_property_id': self.id},
        }

    # Contraintes SQL
    _sql_constraints = [
        (
            'check_expected_price',
            'CHECK(expected_price > 0)',
            'Le prix attendu doit être strictement positif.',
        ),
        (
            'check_selling_price',
            'CHECK(selling_price >= 0)',
            'Le prix de vente doit être positif.',
        ),
    ]

    # Contraintes Python
    @api.constrains('selling_price', 'expected_price')
    def _check_selling_price(self):
        for prop in self:
            if (prop.selling_price > 0 and
                    prop.selling_price < 0.9 * prop.expected_price):
                raise ValidationError(
                    "Le prix de vente ne peut pas être inférieur "
                    "à 90% du prix attendu !"
                )