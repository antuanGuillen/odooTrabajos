{
    'name': "Restaurant Comandes",
    'summary': "Herència de classe, prototip i delegació per a comandes de restauració",
    'author': "Antuan",
    'category': 'Sales',
    'version': '19.0.1.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/comanda_views.xml',
        'views/comanda_inherit_views.xml',
        'views/comanda_urgent_views.xml',
        'views/comanda_especial_views.xml',
        'views/menus.xml',
    ],
    'application': True,
}
