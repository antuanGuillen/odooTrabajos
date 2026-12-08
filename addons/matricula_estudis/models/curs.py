from odoo import api, models, fields
from odoo.exceptions import ValidationError


class MatriculaCurs(models.Model):
    _name = 'matricula.curs'
    _description = 'Curs (oferta formativa)'

    name = fields.Char(string='Nom del curs', required=True)
    data_inici = fields.Date(string="Data d'inici", required=True)
    data_fi = fields.Date(string='Data de fi', required=True)
    edat_minima = fields.Integer(string='Edat mínima', default=0)
    capacitat_maxima = fields.Integer(string='Capacitat màxima', default=20)
    inscripcio_ids = fields.One2many('matricula.inscripcio', 'curs_id', string='Inscripcions')
    places_ocupades = fields.Integer(compute='_compute_places_ocupades', string='Places ocupades')

    # ---- Restriccions SQL ----
    # NOTA Odoo 19: l'atribut clàssic `_sql_constraints` ja no s'aplica; la forma
    # equivalent és declarar `models.Constraint`. Seria l'equivalent de:
    # _sql_constraints = [('capacitat_positiva', 'CHECK(capacitat_maxima > 0)', '...')]
    _capacitat_positiva = models.Constraint(
        'CHECK(capacitat_maxima > 0)',
        'La capacitat màxima del curs ha de ser superior a zero.',
    )

    @api.depends('inscripcio_ids')
    def _compute_places_ocupades(self):
        for record in self:
            record.places_ocupades = len(record.inscripcio_ids)

    # ---- Restriccions Python ----
    @api.constrains('data_inici', 'data_fi')
    def _check_dates(self):
        for record in self:
            if record.data_inici and record.data_fi and record.data_fi < record.data_inici:
                raise ValidationError(
                    "La data de fi del curs no pot ser anterior a la data d'inici.")
