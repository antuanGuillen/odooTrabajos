from odoo import models, fields


class BasquetJugador(models.Model):
    _name = 'basquet.jugador'
    _description = 'Jugador de bàsquet'

    name = fields.Char(string='Nom del jugador', required=True)

    # Domain: sols equips que tinguen un estadi assignat
    equip_id = fields.Many2one(
        'basquet.equip',
        string='Equip',
        domain="[('estadi_id', '!=', False)]",
    )
    estadi_nom = fields.Char(
        string="Estadi de l'equip",
        related='equip_id.estadi_id.name',
        store=True,
    )
    es_capita = fields.Boolean(string='És capità')
