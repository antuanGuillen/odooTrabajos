from odoo import models, fields


class BasquetPavello(models.Model):
    _name = 'basquet.pavello'
    _description = 'Pavelló / Estadi'

    name = fields.Char(string='Nom del pavelló', required=True)
    ciutat = fields.Char(string='Ciutat')
