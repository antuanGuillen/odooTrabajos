from odoo import models, fields


class MatriculaAlumne(models.Model):
    _name = 'matricula.alumne'
    _description = 'Alumne'

    name = fields.Char(string='Nom', required=True)
    nif = fields.Char(string='NIF', required=True)
    edat = fields.Integer(string='Edat')
    inscripcio_ids = fields.One2many('matricula.inscripcio', 'alumne_id', string='Inscripcions')

    # ---- Restriccions SQL ----
    # Equivalent a:
    # _sql_constraints = [
    #     ('nif_unic', 'UNIQUE(nif)', 'El NIF ha de ser únic.'),
    #     ('edat_positiva', 'CHECK(edat > 0)', "L'edat ha de ser un número positiu."),
    # ]
    _nif_unic = models.Constraint(
        'UNIQUE(nif)',
        "Ja existeix un alumne amb aquest NIF. El NIF ha de ser únic.",
    )
    _edat_positiva = models.Constraint(
        'CHECK(edat > 0)',
        "L'edat de l'alumne ha de ser un número positiu.",
    )
