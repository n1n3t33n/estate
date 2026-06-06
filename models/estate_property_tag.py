from odoo import fields, models

class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Tag de propriété immobilière"
    _order = "name asc"  # Tri alphabétique

    name = fields.Char(required=True)
    color = fields.Integer(string="Couleur")  # Champ couleur pour les tags

    _sql_constraints = [
        (
            'check_tag_name_unique',
            'UNIQUE(name)',
            'Le nom du tag doit être unique.',
        ),
    ]