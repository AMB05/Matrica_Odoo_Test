from odoo import fields, models

class CrmSegmentProduct(models.Model):
    _name = "crm.segment.product"
    _description = "CRM Segment Product"
    _order = "name"

    name = fields.Char(string="Nama Segment Product", required=True, index=True)
    active = fields.Boolean(default=True)
