from datetime import date

from odoo import api, fields, models

class SchoolStudent(models.Model):
    _name = "school.student"
    _description = "Siswa"
    _order = "name"

    name = fields.Char(string="Nama Siswa", required=True)
    nis = fields.Char(string="NIS", required=True, index=True)
    photo = fields.Image(string="Foto")
    gender = fields.Selection(
        selection=[
            ("male", "Laki-laki"),
            ("female", "Perempuan"),
        ],
        string="Jenis Kelamin",
        required=True,
    )
    birth_date = fields.Date(string="Tanggal Lahir")
    age = fields.Integer(string="Usia", compute="_compute_age", store=True)
    religion = fields.Char(string="Agama")
    father_name = fields.Char(string="Nama Ayah")
    mother_name = fields.Char(string="Nama Ibu")
    address = fields.Text(string="Alamat")
    class_id = fields.Many2one(comodel_name="school.class", string="Kelas")

    @api.depends("birth_date")
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.birth_date:
                rec.age = today.year - rec.birth_date.year - (
                    (today.month, today.day) < (rec.birth_date.month, rec.birth_date.day)
                )
            else:
                rec.age = 0
