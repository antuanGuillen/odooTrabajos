{
    'name': "RPG Base",
    'summary': "Joc de rol: personatges, classes, missions, habilitats i gremis",
    'author': "Antuan",
    'category': 'Games',
    'version': '19.0.1.0',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/rpg_views.xml',
        'views/rpg_kanban_views.xml',
        'views/rpg_menus.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'rpg_base/static/src/css/rpg_styles.css',
        ],
    },
    'application': True,
}
