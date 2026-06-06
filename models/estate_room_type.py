from odoo import fields, models

class EstateRoomType(models.Model):
    _name = "estate.room.type"
    _description = "Type de pièce"
    _order = "name asc"

    name = fields.Char(string="Libellé", required=True)
    description = fields.Text(string="Description")
    room_ids = fields.One2many(
        "estate.room",
        "room_type_id",
        string="Pièces liées",
    )

    _sql_constraints = [
        (
            'check_room_type_name_unique',
            'UNIQUE(name)',
            'Le libellé du type de pièce doit être unique.',
        ),
    ]