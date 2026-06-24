from odoo import api, models

class ReportStudentCard(models.AbstractModel):
    _name = "report.matrica_school_management.report_student_card"
    _description = "Student Card Report"

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env["school.student"].browse(docids)
        return {
            "doc_ids": docids,
            "doc_model": "school.student",
            "docs": docs,
        }
