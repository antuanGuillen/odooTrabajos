from odoo import models, fields


class Etiqueta(models.Model):
    _name = 'venda_entrades_segures.etiqueta'
    _description = "Etiqueta d'entrada"

    name = fields.Char(string='Nom', required=True)
    color = fields.Integer(string='Color')
