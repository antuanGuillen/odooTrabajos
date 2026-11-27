# from odoo import http


# class AvametWeather(http.Controller):
#     @http.route('/avamet_weather/avamet_weather', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/avamet_weather/avamet_weather/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('avamet_weather.listing', {
#             'root': '/avamet_weather/avamet_weather',
#             'objects': http.request.env['avamet_weather.avamet_weather'].search([]),
#         })

#     @http.route('/avamet_weather/avamet_weather/objects/<model("avamet_weather.avamet_weather"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('avamet_weather.object', {
#             'object': obj
#         })

