from odoo import api, models, fields
from odoo.exceptions import ValidationError


class MatriculaInscripcio(models.Model):
    _name = 'matricula.inscripcio'
    _description = "Inscripció d'un alumne en un curs"

    name = fields.Char(compute='_compute_name', store=True)
    curs_id = fields.Many2one('matricula.curs', string='Curs', required=True, ondelete='cascade')
    alumne_id = fields.Many2one(
        'matricula.alumne',
        string='Alumne',
        required=True,
        ondelete='cascade',
        # El domini també es declara al Python perquè `fields_get` el retorne
        domain="[('id', 'in', alumne_elegible_ids)]",
    )
    data_inscripcio = fields.Date(
        string="Data d'inscripció", required=True, default=fields.Date.context_today)

    # Filtre dinàmic: alumnes que poden matricular-se al curs seleccionat
    alumne_elegible_ids = fields.Many2many(
        'matricula.alumne',
        string='Alumnes elegibles',
        compute='_compute_alumne_elegible_ids',
        store=False,
    )

    @api.depends('alumne_id.name', 'curs_id.name')
    def _compute_name(self):
        for record in self:
            record.name = '%s / %s' % (record.alumne_id.name or '', record.curs_id.name or '')

    @api.depends('curs_id', 'curs_id.edat_minima', 'curs_id.inscripcio_ids.alumne_id')
    def _compute_alumne_elegible_ids(self):
        Alumne = self.env['matricula.alumne']
        for record in self:
            if not record.curs_id:
                record.alumne_elegible_ids = Alumne.search([])
                continue
            ja_matriculats = record.curs_id.inscripcio_ids.filtered(
                lambda i: i._origin.id != record._origin.id
            ).alumne_id
            record.alumne_elegible_ids = Alumne.search([
                ('edat', '>=', record.curs_id.edat_minima),
                ('id', 'not in', ja_matriculats.ids),
            ])

    # ---- Restriccions Python ----
    @api.constrains('data_inscripcio', 'curs_id')
    def _check_data_inscripcio(self):
        for record in self:
            curs = record.curs_id
            if not (curs.data_inici <= record.data_inscripcio <= curs.data_fi):
                raise ValidationError(
                    "La data d'inscripció (%s) ha d'estar entre la data d'inici (%s) "
                    "i la data de fi (%s) del curs." % (
                        record.data_inscripcio, curs.data_inici, curs.data_fi))

    @api.constrains('alumne_id', 'curs_id')
    def _check_edat_minima(self):
        for record in self:
            if record.alumne_id.edat < record.curs_id.edat_minima:
                raise ValidationError(
                    "L'alumne %s té %s anys i el curs requereix una edat mínima de %s." % (
                        record.alumne_id.name, record.alumne_id.edat, record.curs_id.edat_minima))

    @api.constrains('curs_id')
    def _check_capacitat(self):
        for record in self:
            curs = record.curs_id
            # La inscripció actual ja està comptada: si superem el màxim, el curs estava ple
            if len(curs.inscripcio_ids) > curs.capacitat_maxima:
                raise ValidationError(
                    "El curs %s ja ha arribat a la seua capacitat màxima (%s places)." % (
                        curs.name, curs.capacitat_maxima))

    @api.constrains('alumne_id', 'curs_id')
    def _check_duplicat(self):
        for record in self:
            duplicats = self.search_count([
                ('alumne_id', '=', record.alumne_id.id),
                ('curs_id', '=', record.curs_id.id),
                ('id', '!=', record.id),
            ])
            if duplicats:
                raise ValidationError("L'alumne ja està matriculat en aquest curs.")
