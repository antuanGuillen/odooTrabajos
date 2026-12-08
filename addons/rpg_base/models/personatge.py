from odoo import models, fields

CLASSES = [
    ('guerrer', 'Guerrer'),
    ('mag', 'Mag'),
    ('lladre', 'Lladre'),
    ('clergue', 'Clergue'),
    ('arquer', 'Arquer'),
]


class RpgPersonatge(models.Model):
    _name = 'rpg.personatge'
    _description = 'Personatge (heroi)'
    _order = 'nivell desc, name'

    name = fields.Char(string='Nom', required=True)
    image = fields.Image(string='Imatge', max_width=512, max_height=512)
    classe = fields.Selection(CLASSES, string='Classe', default='guerrer', required=True)
    classe_id = fields.Many2one('rpg.classe', string='Classe (detall)')
    nivell = fields.Integer(string='Nivell', default=1)
    descripcio = fields.Text(string='Descripció')
    color = fields.Integer(string='Color')
    actiu = fields.Boolean(string='Actiu', default=True)
    llegendari = fields.Boolean(string='Llegendari')
    vida = fields.Integer(string='Vida', default=100)
    mana = fields.Integer(string='Mana')
    experiencia = fields.Float(string='Experiència (%)')
    data_creacio = fields.Date(string='Data de creació', default=fields.Date.context_today)
    historial = fields.Text(string='Historial')

    state = fields.Selection([
        ('nou', 'Nou'),
        ('actiu', 'En aventura'),
        ('ferit', 'Ferit'),
        ('bloquejat', 'Bloquejat'),
    ], string='Estat', default='nou', required=True)

    gremi_id = fields.Many2one('rpg.gremi', string='Gremi')

    # Many2many: habilitats compartides (tags + creació amb tripletes al demo)
    habilitat_ids = fields.Many2many(
        'rpg.habilitat',
        relation='rpg_personatge_habilitat_rel',
        column1='personatge_id',
        column2='habilitat_id',
        string='Habilitats',
    )
    # One2many: habilitats exclusives del personatge (agafen l'ID del pare)
    habilitat_propia_ids = fields.One2many('rpg.habilitat', 'personatge_id', string='Habilitats exclusives')

    # Many2one amb domain: sols missions actives
    missio_actual_id = fields.Many2one(
        'rpg.missio', string='Missió actual', domain="[('state', '=', 'activa')]")
    # Many2many amb subvista list embeguda al formulari
    missio_ids = fields.Many2many('rpg.missio', string='Missions realitzades')

    def action_iniciar(self):
        self.write({'state': 'actiu'})

    def action_bloquejar(self):
        self.write({'state': 'bloquejat'})

    def action_desbloquejar(self):
        self.write({'state': 'actiu'})
