from odoo import fields, models

class MatricaApiLog(models.Model):
    _name = "matrica.api.log"
    _description = "API Log"
    _order = "tanggal desc, id desc"

    nama = fields.Char(string="Nama", required=True)
    tanggal = fields.Datetime(string="Tanggal", required=True, default=fields.Datetime.now)
    tipe = fields.Selection(
        selection=[
            ("check_in", "Check In"),
            ("check_out", "Check Out"),
        ],
        string="Tipe",
        required=True,
    )
    longitude = fields.Float(string="Longitude")
    latitude = fields.Float(string="Latitude")
