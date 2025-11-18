from odoo import models, fields, api
import requests
import json


class Inventory(models.Model):
    _name = "inventory.imported"
    _description = "Imported Inventory"

    name = fields.Char(string="Inventory Title")
    api_token = fields.Char(string="API Token")
    field_ids = fields.One2many("inventory.field", "inventory_id", string="Fields")

    def import_from_api(self):
        self.ensure_one()

        if not self.api_token:
            raise ValueError("API token is required")

        base_url = self.env['ir.config_parameter'].sudo().get_param(
            'inventory.api.base_url'
        )

        if not base_url:
            raise ValueError("Base API URL is not configured in System Parameters")

        url = f"{base_url}/external/inventory/{self.api_token}"

        response = requests.get(url)
        if response.status_code != 200:
            raise ValueError("Failed to fetch data from external API")

        data = response.json()
        self.name = data.get("title")

        self.field_ids.unlink()

        fields_data = data.get("fields", [])
        aggregates = data.get("aggregates", {})

        field_records = []

        for f in fields_data:
            agg = aggregates.get(f["title"], {})

            if f["type"] == "NUMERIC":
                field_records.append((0, 0, {
                    "title": f["title"],
                    "type": f["type"],
                    "min_value": agg.get("min"),
                    "max_value": agg.get("max"),
                    "average": agg.get("average"),
                }))
            else:
                field_records.append((0, 0, {
                    "title": f["title"],
                    "type": f["type"],
                    "top_values": json.dumps(agg.get("topValues", [])),
                }))

        self.field_ids = field_records
