{
    "name": "Sale Order Tracking",
    "version": "1.0",
    "category": "Sales",
    "summary": "Adds tracking field to Sale Orders with team-based security",
    "author": "Your Name",
    "depends": ["sale", "sales_team"],
    "data": [
        "security/ir.model.access.csv",
        "security/sale_order_rules.xml",
        "views/sale_order_view.xml",
    ],
    "installable": True,
    "application": False,
}
