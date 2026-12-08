from odoo import models, fields


class BasquetEquip(models.Model):
    _name = 'basquet.equip'
    _description = 'Equip de bàsquet'

    name = fields.Char(string="Nom de l'equip", required=True)
    ciutat = fields.Char(string='Ciutat')
    jugador_ids = fields.One2many('basquet.jugador', 'equip_id', string='Jugadors')

    # Domain: sols estadis de la mateixa ciutat que l'equip
    estadi_id = fields.Many2one(
        'basquet.pavello',
        string='Estadi principal',
        domain="[('ciutat', '=', ciutat)]",
    )

    # Dues M2M sobre el mateix model -> taula intermèdia explícita en cadascuna
    equips_agermanats_ids = fields.Many2many(
        'basquet.equip',
        relation='basquet_equip_agermanats_rel',
        column1='equip_id',
        column2='agermanat_id',
        string='Equips agermanats',
    )
    equips_rivals_ids = fields.Many2many(
        'basquet.equip',
        relation='basquet_equip_rivals_rel',
        column1='equip_id',
        column2='rival_id',
        string='Rivals històrics',
    )
