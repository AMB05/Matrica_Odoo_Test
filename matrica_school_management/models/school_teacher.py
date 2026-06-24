from datetime import date

from odoo import api, fields, models

class SchoolTeacher(models.Model):
    _name = "school.teacher"
    _description = "Guru"
    _order = "name"

    name = fields.Char(string="Nama Guru", required=True)
    nip = fields.Char(string="NIP", required=True, index=True)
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
    phone = fields.Char(string="No. Telepon")
    address = fields.Text(string="Alamat")
    last_education = fields.Char(string="Pendidikan Terakhir")
    major = fields.Char(string="Jurusan")
    year_graduation = fields.Integer(string="Tahun Lulus")
    subject_ids = fields.One2many("school.subject", "teacher_id", string="Mata Pelajaran")
    class_ids = fields.One2many("school.class", "homeroom_teacher_id", string="Kelas Wali")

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
