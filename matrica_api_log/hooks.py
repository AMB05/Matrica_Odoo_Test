import uuid

from odoo import api

API_TOKEN_KEY = "matrica_api_log.api_token"


def post_init_hook(env):
    icp = env["ir.config_parameter"].sudo()

    token = icp.get_param(API_TOKEN_KEY)
    if not token:
        token = uuid.uuid4().hex
        icp.set_param(API_TOKEN_KEY, token)

    config = env["matrica.api.config"].sudo().search([], limit=1)
    if config:
        if not config.api_token:
            config.api_token = token
    else:
        env["matrica.api.config"].sudo().create({
            "name": "API Configuration",
            "api_token": token,
        })