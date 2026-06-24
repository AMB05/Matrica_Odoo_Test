{
    "name": "Matrica Sale Purchase Excel Report",
    "version": "17.0.1.0.0",
    "category": "Reporting",
    "summary": "Wizard report excel gabungan sale dan purchase",
    "depends": ["sale_management", "purchase"],
    "data": [
        "security/ir.model.access.csv",
        "views/report_wizard_views.xml",
        "views/report_menu.xml",
    ],
    "application": False,
    "installable": True,
    "license": "LGPL-3",
}
