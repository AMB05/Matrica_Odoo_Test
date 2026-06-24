from odoo import fields, models

class SchoolClass(models.Model):
    _name = "school.class"
    _description = "Kelas"
    _order = "name"

    name = fields.Char(string="Nama Kelas", required=True)
    homeroom_teacher_id = fields.Many2one(
        comodel_name="school.teacher",
        string="Wali Kelas",
    )
    student_ids = fields.One2many("school.student", "class_id", string="Siswa")
    schedule_ids = fields.One2many("school.schedule", "class_id", string="Jadwal")
