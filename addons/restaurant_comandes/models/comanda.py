from odoo import models, fields


class RestaurantComanda(models.Model):
    """Model base."""
    _name = 'restaurant.comanda'
    _description = 'Comanda de restaurant'
    _order = 'data_comanda desc'

    name = fields.Char(string='Referència', required=True)
    data_comanda = fields.Datetime(string='Data de la comanda', default=fields.Datetime.now)
    estat = fields.Selection([
        ('esborrany', 'Esborrany'),
        ('enviat', 'Enviat'),
        ('lliurat', 'Lliurat'),
    ], string='Estat', default='esborrany', required=True)
