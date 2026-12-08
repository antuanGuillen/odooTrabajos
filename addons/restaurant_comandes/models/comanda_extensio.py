from odoo import models, fields


class RestaurantComandaExtensio(models.Model):
    """Herència de CLASSE (extensió): mateix model i mateixa taula."""
    _inherit = 'restaurant.comanda'

    instruccions_lliurament = fields.Text(string='Instruccions de lliurament')
