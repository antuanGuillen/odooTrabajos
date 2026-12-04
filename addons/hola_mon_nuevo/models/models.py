
from odoo import models, fields


class HolaMon(models.Model):
    _name = 'hola.mon'
    _description = 'Mi primer módulo Hola Mundo'
    _rec_name = 'name'

    # 1. Char
    name = fields.Char(
        string='Nombre',
        required=True
    )

    # 2. Integer
    numero = fields.Integer(
        string='Número',
        default=0
    )

    # 3. Text
    descripcion = fields.Text(
        string='Descripción'
    )

    # 4. Float
    precio = fields.Float(
        string='Precio',
        default=0.0
    )

    # 5. Boolean
    activo = fields.Boolean(
        string='Activo',
        default=True
    )

    # 6. Date
    fecha = fields.Date(
        string='Fecha',
        default=fields.Date.context_today
    )

    # 7. Datetime
    fecha_hora = fields.Datetime(
        string='Fecha y hora',
        default=fields.Datetime.now
    )

    # 8. Html
    contenido_html = fields.Html(
        string='Contenido HTML'
    )

    # 9. Binary
    archivo = fields.Binary(
        string='Archivo',
        attachment=True
    )

    # 10. Image
    imagen = fields.Image(
        string='Imagen',
        max_width=512,
        max_height=512
    )

    # 11. Selection: exactamente tres opciones
    estado = fields.Selection(
        [
            ('borrador', 'Borrador'),
            ('proceso', 'En proceso'),
            ('finalizado', 'Finalizado'),
        ],
        string='Estado',
        default='borrador',
        required=True
    )
