{
    "name": "Matrica API Log",
    "version": "17.0.1.0.0",
    "category": "Tools",
    "summary": "Module API dengan autentikasi token",
    "depends": ["base", "web"],
    "data": [
        "security/ir.model.access.csv",
        "views/api_log_views.xml",
        "views/api_config_views.xml",
        "views/api_menu.xml",
    ],
    "post_init_hook": "post_init_hook",
    "application": False,
    "installable": True,
    "license": "LGPL-3",
}
