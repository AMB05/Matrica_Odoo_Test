import uuid

from odoo import fields, models

API_TOKEN_KEY = "matrica_api_log.api_token"

class MatricaApiConfig(models.Model):
    _name = "matrica.api.config"
    _description = "Matrica API Configuration"
    _rec_name = "name"

    name = fields.Char(string="Name", default="API Configuration", required=True)
    api_token = fields.Char(string="API Token", readonly=False)

    def action_regenerate_token(self):
        self.ensure_one()
        new_token = uuid.uuid4().hex
        self.api_token = new_token
        self.env["ir.config_parameter"].sudo().set_param(API_TOKEN_KEY, new_token)
        return True

    def write(self, vals):
        res = super().write(vals)
        if "api_token" in vals:
            self.env["ir.config_parameter"].sudo().set_param(API_TOKEN_KEY, vals["api_token"] or "")
        return res

    @classmethod
    def _sync_default_token(cls, env):
        icp = env["ir.config_parameter"].sudo()
        token = icp.get_param(API_TOKEN_KEY)
        if not token:
            token = uuid.uuid4().hex
            icp.set_param(API_TOKEN_KEY, token)

        record = env["matrica.api.config"].sudo().search([], limit=1)
        if record:
            if not record.api_token:
                record.api_token = token
        else:
            env["matrica.api.config"].sudo().create({
                "name": "API Configuration",
                "api_token": token,
            })
