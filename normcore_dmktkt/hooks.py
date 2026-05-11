# -*- coding: utf-8 -*-
app_name = "normcore_dmktkt"
app_title = "NormCore ĐMKTKT"
app_publisher = "NormCore Team"
app_description = "Phần mềm Xây dựng Định mức Kinh tế Kỹ thuật Dịch vụ Y tế"
app_email = "info@miyano.com.vn"
app_license = "MIT"
required_apps = ["frappe"]

# Document Events
doc_events = {
    "Norm Sheet": {
        "validate": "normcore_dmktkt.norm.doctype.norm_sheet.norm_sheet.calculate_totals",
        "on_submit": "normcore_dmktkt.norm.doctype.norm_sheet.norm_sheet.on_norm_sheet_submit",
        "on_cancel": "normcore_dmktkt.norm.doctype.norm_sheet.norm_sheet.on_norm_sheet_cancel",
    },
    "Staff Position": {
        "validate": "normcore_dmktkt.master_data.doctype.staff_position.staff_position.calculate_cost_per_minute",
    },
    "Medical Equipment": {
        "validate": "normcore_dmktkt.master_data.doctype.medical_equipment.medical_equipment.calculate_depreciation",
    },
    "Reagent": {
        "validate": "normcore_dmktkt.master_data.doctype.reagent.reagent.calculate_unit_prices",
    },
    "Technical Procedure": {
        "validate": "normcore_dmktkt.procedure.doctype.technical_procedure.technical_procedure.calculate_totals",
    },
}

# Scheduled Tasks
scheduler_events = {
    "daily": [
        "normcore_dmktkt.legal_doc.tasks.check_legal_document_expiry",
    ],
    "weekly": [
        "normcore_dmktkt.norm.tasks.generate_pending_approval_summary",
    ],
    "monthly": [
        "normcore_dmktkt.master_data.tasks.check_price_changes",
    ],
}

# Workflows
workflows = [
    {
        "doctype": "Workflow",
        "name": "Norm Sheet Approval",
        "document_type": "Norm Sheet",
        "is_active": 1,
        "workflow_state_field": "workflow_state",
    }
]

# Fixtures
fixtures = [
    {"dt": "Workflow", "filters": [["name", "=", "Norm Sheet Approval"]]},
    {"dt": "Workflow State"},
    {"dt": "Workflow Action Master"},
]

# Website
website_route_rules = []

# Jinja
jinja = {"methods": []}

# Override whitelisted
override_whitelisted_methods = {}
