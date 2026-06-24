from odoo import fields, models

class SchoolSchedule(models.Model):
    _name = "school.schedule"
    _description = "Jadwal"
    _order = "day, time"

    day = fields.Selection(
        selection=[
            ("monday", "Senin"),
            ("tuesday", "Selasa"),
            ("wednesday", "Rabu"),
            ("thursday", "Kamis"),
            ("friday", "Jumat"),
            ("saturday", "Sabtu"),
            ("sunday", "Minggu"),
        ],
        string="Hari",
        required=True,
    )
    time = fields.Char(string="Jam", required=True)
    class_id = fields.Many2one(comodel_name="school.class", string="Kelas", required=True)
    subject_id = fields.Many2one(comodel_name="school.subject", string="Mata Pelajaran", required=True)
