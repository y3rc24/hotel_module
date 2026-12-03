# noinspection PyStatementEffect

{
    'name': 'HOTEL',
    'version': '15.0.1.0.0',
    'summary': 'My second Odoo module',
    'author': 'Khalid',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/guests.xml',
        'data/guests_data.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'demo': [],
    'sequence': -99,
    'qweb': [],
    'test': [],
}
