from datetime import timedelta

from markupsafe import escape

from odoo import api, models, fields

TAXA_GESTIO = 0.10  # 10 % fix


class Tiquet(models.Model):
    _name = 'venda_entrades_segures.tiquet'
    _description = 'Entrada nominal'

    name = fields.Char(string='Referència', compute='_compute_name', store=True)

    comprador_id = fields.Many2one('res.partner', string='Comprador', required=True)
    esdeveniment_id = fields.Many2one(
        'venda_entrades_segures.esdeveniment', string='Esdeveniment', required=True)

    preu_final = fields.Float(
        string='Preu final', compute='_compute_preu_final', store=True)
    codi_seguretat = fields.Char(
        string='Codi de seguretat', compute='_compute_codi_seguretat', store=True)
    data_limit_acces = fields.Datetime(
        string="Data límit d'accés", compute='_compute_data_limit_acces')
    foto_comprador = fields.Image(
        string='Foto del comprador', compute='_compute_foto_comprador')
    clausules_legals = fields.Html(
        string='Clàusules legals', compute='_compute_clausules_legals', sanitize=False)

    etiquetes_ids = fields.Many2many(
        'venda_entrades_segures.etiqueta',
        relation='ves_tiquet_etiqueta_rel',
        column1='tiquet_id',
        column2='etiqueta_id',
        string='Etiquetes',
        default=lambda self: self._get_default_tags(),
    )
    entrades_relacionades_ids = fields.Many2many(
        'venda_entrades_segures.tiquet',
        relation='ves_tiquet_relacionat_rel',
        column1='tiquet_id',
        column2='relacionat_id',
        string='Entrades relacionades',
        compute='_compute_entrades_relacionades',
    )

    # ---------- DEFAULT ----------
    @api.model
    def _get_default_tags(self):
        tags = self.env['venda_entrades_segures.etiqueta']
        for xmlid in ('venda_entrades_segures.etiqueta_nominal',
                      'venda_entrades_segures.etiqueta_no_reemborsable'):
            tag = self.env.ref(xmlid, raise_if_not_found=False)
            if tag:
                tags |= tag
        return tags.ids

    # ---------- COMPUTES ----------
    @api.depends('esdeveniment_id.name', 'comprador_id.name')
    def _compute_name(self):
        for record in self:
            record.name = '%s - %s' % (record.esdeveniment_id.name or '',
                                       record.comprador_id.name or '')

    @api.depends('esdeveniment_id.preu_base')
    def _compute_preu_final(self):
        for record in self:
            record.preu_final = record.esdeveniment_id.preu_base * (1 + TAXA_GESTIO)

    @api.depends('comprador_id.name', 'esdeveniment_id')
    def _compute_codi_seguretat(self):
        for record in self:
            if record.comprador_id and record.esdeveniment_id:
                nom = (record.comprador_id.name or '').upper().replace(' ', '')
                record.codi_seguretat = '%s-ID-%s' % (nom, record.esdeveniment_id.id)
            else:
                record.codi_seguretat = False

    @api.depends('esdeveniment_id.data_inici')
    def _compute_data_limit_acces(self):
        for record in self:
            inici = record.esdeveniment_id.data_inici
            record.data_limit_acces = inici - timedelta(hours=2) if inici else False

    @api.depends('comprador_id.image_1920')
    def _compute_foto_comprador(self):
        for record in self:
            record.foto_comprador = record.comprador_id.image_1920

    @api.depends('comprador_id.name')
    def _compute_clausules_legals(self):
        for record in self:
            nom = escape(record.comprador_id.name or '')
            record.clausules_legals = (
                '<p>Aquesta entrada és <b>nominal</b> i pertany exclusivament a '
                '<b>%s</b>.</p>'
                '<ul>'
                '<li>Queda prohibida la revenda o cessió a tercers.</li>'
                "<li>Es requerirà el document d'identitat del titular a l'accés.</li>"
                "<li>L'entrada no és reemborsable.</li>"
                '</ul>' % nom
            )

    @api.depends('esdeveniment_id', 'comprador_id')
    def _compute_entrades_relacionades(self):
        Tiquet = self.env['venda_entrades_segures.tiquet']
        for record in self:
            if not record.esdeveniment_id:
                record.entrades_relacionades_ids = False
                continue
            # "Mateixa sessió" = mateix usuari que les ha creades (create_uid)
            usuari = record._origin.create_uid.id or self.env.uid
            domain = [
                ('esdeveniment_id', '=', record.esdeveniment_id.id),
                '|',
                ('create_uid', '=', usuari),
                ('comprador_id', '=', record.comprador_id.id),
            ]
            if record._origin.id:
                domain.append(('id', '!=', record._origin.id))
            record.entrades_relacionades_ids = Tiquet.search(domain)
