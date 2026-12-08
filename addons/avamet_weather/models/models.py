# from odoo import models, fields, api


# class avamet_weather(models.Model):
#     _name = 'avamet_weather.avamet_weather'
#     _description = 'avamet_weather.avamet_weather'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

