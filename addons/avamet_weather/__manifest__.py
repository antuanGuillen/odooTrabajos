{
    'name': 'AVAMET Weather',
    'version': '19.0.1.0.0',
    'summary': 'Gestión de datos meteorológicos de AVAMET',
    'description': """
        Aplicación para gestionar información meteorológica:
        registros, fotografías, búsquedas, resúmenes diarios,
        importación JSON y validación de datos.
    """,
    'category': 'Weather',
    'author': 'Desarrollo propio',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/weather_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
}
