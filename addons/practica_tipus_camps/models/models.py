from odoo import models, fields


class PracticaCamps(models.Model):
    _name = 'practica_tipus_camps.registre'
    _description = 'Registre amb tots els tipus de camps'

    name = fields.Char(string='Nom', required=True)                       # char
    quantitat = fields.Integer(string='Quantitat', required=True)          # integer
    descripcio = fields.Text(string='Descripció')                          # text
    preu = fields.Float(string='Preu', digits=(10, 2), required=True)     # float
    actiu = fields.Boolean(string='Actiu', default=True)                   # boolean
    data = fields.Date(string='Data', default=fields.Date.context_today)   # date
    data_hora = fields.Datetime(string='Data i hora', default=fields.Datetime.now)  # datetime
    contingut_html = fields.Html(string='Contingut HTML')                  # html
    fitxer = fields.Binary(string='Fitxer adjunt')                         # binary
    fitxer_nom = fields.Char(string='Nom del fitxer')
    imatge = fields.Image(string='Imatge', max_width=512, max_height=512)  # image
    estat = fields.Selection([                                             # selection (3 opcions)
        ('esborrany', 'Esborrany'),
        ('confirmat', 'Confirmat'),
        ('finalitzat', 'Finalitzat'),
    ], string='Estat', default='esborrany', required=True)
