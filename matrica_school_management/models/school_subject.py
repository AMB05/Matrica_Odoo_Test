from odoo import fields, models

class SchoolSubject(models.Model):
    _name = "school.subject"
    _description = "Mata Pelajaran"
    _order = "name"

    name = fields.Char(string="Nama Mata Pelajaran", required=True)
    major = fields.Char(string="Jurusan")
    teacher_id = fields.Many2one(comodel_name="school.teacher", string="Guru")
    schedule_ids = fields.One2many("school.schedule", "subject_id", string="Jadwal")
