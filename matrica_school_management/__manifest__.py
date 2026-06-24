{
    "name": "Matrica School Management",
    "version": "17.0.1.0.0",
    "category": "Education",
    "summary": "Module sekolah sesuai ERD technical test",
    "depends": ["base", "web"],
    "data": [
        "security/ir.model.access.csv",
        "report/report_student_card_action.xml",
        "report/report_student_card_templates.xml",
        "views/school_menu.xml",
        "views/school_teacher_views.xml",
        "views/school_class_views.xml",
        "views/school_subject_views.xml",
        "views/school_student_views.xml",
        "views/school_schedule_views.xml",
        
    ],
    "application": True,
    "installable": True,
    "license": "LGPL-3",
}
