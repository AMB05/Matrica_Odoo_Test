from odoo import fields, models

class CrmLeadTaskProgress(models.Model):
    _name = "crm.lead.task.progress"
    _description = "CRM Lead Task Progress"
    _order = "deadline asc, id desc"

    lead_id = fields.Many2one(
        comodel_name="crm.lead",
        string="Pipeline",
        required=True,
        ondelete="cascade",
    )
    task = fields.Char(string="Task", required=True)
    deadline = fields.Date(string="Deadline")
    status = fields.Selection(
        selection=[
            ("todo", "To do"),
            ("progress", "Progress"),
            ("done", "Done"),
        ],
        string="Status",
        default="todo",
        required=True,
    )
