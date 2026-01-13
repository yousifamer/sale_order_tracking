from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = "sale.order"

    tracking = fields.Char(
        string="Tracking",
        help="Tracking number or reference"
    )
