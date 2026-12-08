from odoo import models, fields


class RpgClasse(models.Model):
    _name = 'rpg.classe'
    _description = 'Classe de personatge'

    name = fields.Char(string='Nom', required=True)
    vida_base = fields.Integer(string='Vida base', default=100)
    usa_mana = fields.Boolean(string='Usa mana')
    descripcio = fields.Char(string='Descripció')
