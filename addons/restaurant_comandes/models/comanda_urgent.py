from odoo import api, models, fields


class ComandaUrgent(models.Model):
    """Herència per PROTOTIP: copia la definició de restaurant.comanda
    en un model nou amb la seua pròpia taula (comanda_urgent)."""
    _name = 'comanda.urgent'
    _inherit = 'restaurant.comanda'
    _description = 'Comanda urgent'

    recarrec_urgencia = fields.Float(string="Recàrrec d'urgència")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            nom = vals.get('name') or ''
            if not nom.startswith('URGENT/'):
                vals['name'] = 'URGENT/' + nom
        return super().create(vals_list)
