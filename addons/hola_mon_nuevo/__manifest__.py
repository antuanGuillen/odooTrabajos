
{
    'name': 'Hola Mundo',
    'summary': 'Módulo de práctica de Odoo 19',
    'description': 'Módulo educativo con campos básicos y acceso mediante API.',
    'author': 'Estudiante',
    'category': 'Tools',
    'version': '1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
}
