{
    'name': 'Real Estate',
    'version': '1.0',
    'category': 'Real Estate/Brokerage',
    'summary': 'Application de gestion immobiliere',
    'depends': ['base', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_room_type_views.xml',
        'views/estate_room_views.xml',
        'views/estate_rental_views.xml',
        'views/estate_intervention_views.xml',
        'views/estate_property_views.xml',
        'views/estate_property_inherited_views.xml',
        'views/estate_property_report.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}