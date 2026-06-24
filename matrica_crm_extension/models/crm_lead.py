from odoo import fields, models

class CrmLead(models.Model):
    _inherit = "crm.lead"

    pelanggan_baru = fields.Boolean(string="Pelanggan Baru")
    segment_pelanggan = fields.Selection(
        selection=[
            ("konstruksi", "Konstruksi"),
            ("perbankan", "Perbankan"),
            ("pemerintah", "Pemerintah"),
            ("bumd_bumn", "BUMD/BUMN"),
            ("kementrian", "Kementrian"),
            ("swasta_lainnya", "Swasta Lainnya"),
        ],
        string="Segment Pelanggan",
    )
    segment_pelanggan_lainnya = fields.Char(string="Segment Pelanggan Lainnya")
    segment_product_id = fields.Many2one(
        comodel_name="crm.segment.product",
        string="Segment Product",
    )
    task_progress_ids = fields.One2many(
        comodel_name="crm.lead.task.progress",
        inverse_name="lead_id",
        string="Task Progress",
    )
