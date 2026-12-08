from odoo import models, fields


class RpgGremi(models.Model):
    _name = 'rpg.gremi'
    _description = 'Gremi (Guild)'

    name = fields.Char(string='Nom del gremi', required=True)
    lema = fields.Char(string='Lema')
    membre_ids = fields.One2many('rpg.personatge', 'gremi_id', string='Membres')
