from odoo import models, fields, api
import json


class InventoryField(models.Model):
    _name = "inventory.field"
    _description = "Inventory Field"

    inventory_id = fields.Many2one("inventory.imported")
    title = fields.Char()
    type = fields.Selection([("NUMERIC", "Numeric"), ("TEXT", "Text")])
    min_value = fields.Float()
    max_value = fields.Float()
    average = fields.Float()
    top_values = fields.Text()

    top_values_pretty = fields.Char(
        compute="_compute_top_values_pretty", string="Top Values"
    )

    @api.depends("top_values", "type")
    def _compute_top_values_pretty(self):
        for record in self:
            if record.type != "TEXT":
                record.top_values_pretty = ""
                continue

            try:
                values = json.loads(record.top_values or "[]")
                record.top_values_pretty = ", ".join(
                    f"{v['value']} ({v['count']})" for v in values
                )
            except Exception:
                record.top_values_pretty = record.top_values
