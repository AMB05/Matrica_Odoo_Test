import json
from datetime import datetime, time, timedelta

from odoo import fields, http
from odoo.http import request
from werkzeug.wrappers import Response

API_TOKEN_KEY = "matrica_api_log.api_token"

class MatricaApiController(http.Controller):

    # @http.route(
    #     "/matrica/test",
    #     auth="public",
    #     type="http",
    #     methods=["GET"],
    #     csrf=False,
    # )
    # def test(self, **kw):
    #     return "Controller OK"

    # @http.route(
    #     "/matrica/api/post",
    #     auth="public",
    #     type="http",
    #     csrf=False,
    # )
    # def post_test(self, **kw):
    #     return "POST OK"

    def _json_response(self, payload, status=200):
        return Response(
            json.dumps(payload, ensure_ascii=False, default=str),
            status=status,
            content_type="application/json; charset=utf-8",
        )

    def _check_auth(self):
        auth_header = request.httprequest.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.replace("Bearer ", "", 1).strip()
        else:
            token = request.httprequest.headers.get("X-Api-Token", "").strip()

        expected = request.env["ir.config_parameter"].sudo().get_param(API_TOKEN_KEY)
        return bool(expected and token and token == expected)

    def _parse_dates(self):
        start_date = request.httprequest.args.get("start_date")
        end_date = request.httprequest.args.get("end_date")
        if not start_date or not end_date:
            return None, None, "Parameter start_date dan end_date wajib diisi."

        try:
            start_dt = datetime.combine(fields.Date.from_string(start_date), time.min)
            end_dt = datetime.combine(fields.Date.from_string(end_date) + timedelta(days=1), time.min)
        except Exception:
            return None, None, "Format tanggal harus YYYY-MM-DD."
        return start_dt, end_dt, None

    @http.route("/matrica/api/logs", type="http", auth="public", methods=["GET"], csrf=False, sitemap=False)
    def get_logs(self, **kwargs):
        if not self._check_auth():
            return self._json_response({"Code": 401, "Message": "Unauthorized"}, status=401)

        start_dt, end_dt, err = self._parse_dates()
        if err:
            return self._json_response({"Code": 400, "Message": err}, status=400)

        domain = [
            ("tanggal", ">=", fields.Datetime.to_string(start_dt)),
            ("tanggal", "<", fields.Datetime.to_string(end_dt)),
        ]
        records = request.env["matrica.api.log"].sudo().search(domain, order="tanggal asc")
        data = []
        for rec in records:
            data.append({
                "nama": rec.nama,
                "tanggal": fields.Datetime.to_string(rec.tanggal),
                "tipe": dict(rec._fields["tipe"].selection).get(rec.tipe),
                "longitude": rec.longitude,
                "latitude": rec.latitude,
            })
        return self._json_response({"Code": 200, "Message": "Success", "Data": data})

    @http.route("/matrica/api/logs", type="http", auth="public", methods=["POST"], csrf=False, sitemap=False)
    def post_logs(self, **kwargs):
        if not self._check_auth():
            return self._json_response({"Code": 401, "Message": "Unauthorized"}, status=401)

        try:
            payload = json.loads(request.httprequest.data or b"{}")
        except Exception:
            return self._json_response({"Code": 400, "Message": "Body JSON tidak valid."}, status=400)

        required = ["nama", "tanggal", "tipe", "longitude", "latitude"]
        missing = [field for field in required if field not in payload]
        if missing:
            return self._json_response({"Code": 400, "Message": f"Field wajib belum lengkap: {', '.join(missing)}"}, status=400)

        vals = {
            "nama": payload["nama"],
            "tanggal": payload["tanggal"],
            "tipe": payload["tipe"],
            "longitude": payload["longitude"],
            "latitude": payload["latitude"],
        }
        request.env["matrica.api.log"].sudo().create(vals)
        return self._json_response({"Code": 200, "Message": "Success"})
