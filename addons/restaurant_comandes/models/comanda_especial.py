from odoo import models, fields


class ComandaEspecial(models.Model):
    """Herència per DELEGACIÓ: cada comanda especial té una restaurant.comanda
    associada (comanda_id) i n'exposa els camps com si foren propis."""
    _name = 'comanda.especial'
    _inherits = {'restaurant.comanda': 'comanda_id'}
    _description = 'Comanda especial'

    comanda_id = fields.Many2one(
        'restaurant.comanda', string='Comanda base', required=True, ondelete='cascade')
    regal_promocional = fields.Char(string='Regal promocional')
