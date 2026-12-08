from odoo import models, fields


class RpgMissio(models.Model):
    _name = 'rpg.missio'
    _description = 'Missió'

    name = fields.Char(string='Nom', required=True)
    dificultat = fields.Integer(string='Dificultat', default=1)
    recompensa_xp = fields.Integer(string='Recompensa XP')
    progres = fields.Float(string='Progrés (%)')
    state = fields.Selection([
        ('esborrany', 'Esborrany'),
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('fallida', 'Fallida'),
    ], string='Estat', default='esborrany', required=True)

    def action_activar(self):
        self.write({'state': 'activa'})

    def action_completar(self):
        self.write({'state': 'completada', 'progres': 100})
