import base64
import io
from collections import defaultdict
from datetime import datetime, time, timedelta

import xlsxwriter

from odoo import _, fields, models
from odoo.exceptions import UserError

class SalePurchaseExcelWizard(models.TransientModel):
    _name = "matrica.sale.purchase.excel.wizard"
    _description = "Sale Purchase Excel Wizard"

    date_from = fields.Date(string="Start Date", required=True)
    date_to = fields.Date(string="End Date", required=True)
    file_data = fields.Binary(string="Excel File", readonly=True)
    file_name = fields.Char(string="Filename", readonly=True)

    def _get_datetime_range(self):
        self.ensure_one()
        if self.date_from > self.date_to:
            raise UserError(_("Start date tidak boleh lebih besar dari end date."))

        start_dt = datetime.combine(self.date_from, time.min)
        end_dt = datetime.combine(self.date_to + timedelta(days=1), time.min)
        return start_dt, end_dt

    def _aggregate_purchase(self, start_dt, end_dt):
        domain = [
            ("order_id.date_order", ">=", fields.Datetime.to_string(start_dt)),
            ("order_id.date_order", "<", fields.Datetime.to_string(end_dt)),
            ("order_id.state", "in", ["purchase", "done"]),
            ("display_type", "=", False),
        ]
        grouped = self.env["purchase.order.line"].read_group(
            domain,
            ["product_id", "product_qty:sum", "price_subtotal:sum"],
            ["product_id"],
            lazy=False,
        )

        result = {}
        for row in grouped:
            product = row.get("product_id")
            if not product:
                continue

            product_id, product_name = product
            qty = row.get("product_qty") or row.get("product_qty_sum") or 0.0
            subtotal = row.get("price_subtotal") or row.get("price_subtotal_sum") or 0.0
            avg_price = subtotal / qty if qty else 0.0

            result[product_id] = {
                "name": product_name,
                "qty": qty,
                "avg_price": avg_price,
            }
        return result


    def _aggregate_sale(self, start_dt, end_dt):
        domain = [
            ("order_id.date_order", ">=", fields.Datetime.to_string(start_dt)),
            ("order_id.date_order", "<", fields.Datetime.to_string(end_dt)),
            ("order_id.state", "in", ["sale", "done"]),
            ("display_type", "=", False),
        ]
        grouped = self.env["sale.order.line"].read_group(
            domain,
            ["product_id", "product_uom_qty:sum", "price_subtotal:sum"],
            ["product_id"],
            lazy=False,
        )

        result = {}
        for row in grouped:
            product = row.get("product_id")
            if not product:
                continue

            product_id, product_name = product
            qty = row.get("product_uom_qty") or row.get("product_uom_qty_sum") or 0.0
            subtotal = row.get("price_subtotal") or row.get("price_subtotal_sum") or 0.0
            avg_price = subtotal / qty if qty else 0.0

            result[product_id] = {
                "name": product_name,
                "qty": qty,
                "avg_price": avg_price,
            }
        return result

    def action_generate_excel(self):
        self.ensure_one()
        start_dt, end_dt = self._get_datetime_range()
        purchase_data = self._aggregate_purchase(start_dt, end_dt)
        sale_data = self._aggregate_sale(start_dt, end_dt)

        product_ids = sorted(set(purchase_data) | set(sale_data))
        if not product_ids:
            raise UserError(_("Tidak ada data produk pada rentang tanggal tersebut."))

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})
        sheet = workbook.add_worksheet("Report")

        title_fmt = workbook.add_format({"bold": True, "font_size": 14})
        header_fmt = workbook.add_format({"bold": True, "bg_color": "#D9E2F3", "border": 1})
        cell_fmt = workbook.add_format({"border": 1})
        num_fmt = workbook.add_format({"border": 1, "num_format": "#,##0.00"})
        int_fmt = workbook.add_format({"border": 1, "num_format": "#,##0.00"})

        sheet.write(0, 0, "Laporan Sale & Purchase", title_fmt)
        sheet.write(1, 0, f"Periode: {self.date_from} s/d {self.date_to}")

        headers = [
            "No.",
            "Nama produk",
            "Total quantity pembelian",
            "Total quantity penjualan",
            "Rata-Rata Harga pembelian",
            "Rata-Rata Harga penjualan",
        ]
        for col, header in enumerate(headers):
            sheet.write(3, col, header, header_fmt)

        row = 4
        for index, product_id in enumerate(product_ids, start=1):
            purchase = purchase_data.get(product_id, {})
            sale = sale_data.get(product_id, {})
            product_name = purchase.get("name") or sale.get("name") or ""
            sheet.write(row, 0, index, cell_fmt)
            sheet.write(row, 1, product_name, cell_fmt)
            sheet.write_number(row, 2, float(purchase.get("qty") or 0.0), int_fmt)
            sheet.write_number(row, 3, float(sale.get("qty") or 0.0), int_fmt)
            sheet.write_number(row, 4, float(purchase.get("avg_price") or 0.0), num_fmt)
            sheet.write_number(row, 5, float(sale.get("avg_price") or 0.0), num_fmt)
            row += 1

        sheet.set_column(0, 0, 8)
        sheet.set_column(1, 1, 40)
        sheet.set_column(2, 5, 24)

        workbook.close()
        output.seek(0)

        file_name = f"sale_purchase_report_{self.date_from}_{self.date_to}.xlsx"
        self.write({
            "file_name": file_name,
            "file_data": base64.b64encode(output.read()),
        })

        return {
            "type": "ir.actions.act_window",
            "res_model": "matrica.sale.purchase.excel.wizard",
            "view_mode": "form",
            "res_id": self.id,
            "target": "new",
        }
