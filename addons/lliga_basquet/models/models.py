# from odoo import models, fields, api


# class lliga_basquet(models.Model):
#     _name = 'lliga_basquet.lliga_basquet'
#     _description = 'lliga_basquet.lliga_basquet'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

