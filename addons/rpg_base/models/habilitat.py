from odoo import models, fields


class RpgHabilitat(models.Model):
    _name = 'rpg.habilitat'
    _description = 'Habilitat especial'

    name = fields.Char(string='Nom', required=True)
    poder = fields.Integer(string='Poder', default=10)
    tipus = fields.Selection([
        ('fisica', 'Física'),
        ('magica', 'Màgica'),
        ('suport', 'Suport'),
    ], string='Tipus', default='fisica')
    # Relació pare per a les habilitats exclusives (One2many des del personatge)
    personatge_id = fields.Many2one('rpg.personatge', string='Personatge propietari', ondelete='cascade')
