from odoo import models, fields

class Record(models.Model):
    _name = "modulo.record"
    _description = "Registro"

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripción")
    active = fields.Boolean(string="Activo", default=True)
    date = fields.Date(string="Fecha")
    amount = fields.Float(string="Importe")
