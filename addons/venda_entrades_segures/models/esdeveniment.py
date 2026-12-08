from odoo import models, fields


class Esdeveniment(models.Model):
    _name = 'venda_entrades_segures.esdeveniment'
    _description = 'Esdeveniment (concert o espectacle)'

    name = fields.Char(string='Nom', required=True)
    preu_base = fields.Float(string='Preu base')
    data_inici = fields.Datetime(string="Data d'inici")
    tiquet_ids = fields.One2many('venda_entrades_segures.tiquet', 'esdeveniment_id', string='Entrades')
