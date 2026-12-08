from odoo import models, fields


class RpgAvaluador(models.Model):
    _name = 'rpg.avaluador'
    _description = 'Registre de control per a la verificació automàtica'

    nom_model = fields.Char(string='Nom tècnic del model', required=True)
    ext_id = fields.Char(string='ID extern complet', required=True)
    requisit = fields.Selection([
        ('img', 'Imatge'),
        ('ref', 'Referència'),
        ('dat', 'Data Calculada'),
        ('m2m', 'Relació Many2many'),
    ], string='Requisit', required=True)
