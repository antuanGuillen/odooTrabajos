# from odoo import http


# class HolaMon(http.Controller):
#     @http.route('/hola_mon/hola_mon', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hola_mon/hola_mon/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hola_mon.listing', {
#             'root': '/hola_mon/hola_mon',
#             'objects': http.request.env['hola_mon.hola_mon'].search([]),
#         })

#     @http.route('/hola_mon/hola_mon/objects/<model("hola_mon.hola_mon"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hola_mon.object', {
#             'object': obj
#         })

