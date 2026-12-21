# noinspection PyStatementEffect

{
    'name': 'HOTEL',
    'version': '15.0.1.0.0',
    'summary': 'My second Odoo module',
    'author': 'Khalid',
    'category': 'Tools',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/guests.xml',
        'views/vip_guests.xml',
        'views/five_stars_guests.xml',
        'views/normal_guests.xml',
        'data/guests_data.xml',
        'views/reservation.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'demo': [],
    'sequence': -99,
    'qweb': [],
    'test': [],
}
