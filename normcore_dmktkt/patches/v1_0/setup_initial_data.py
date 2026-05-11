import frappe

def execute():
    """Thiết lập dữ liệu ban đầu"""
    # Create DMKTKT Settings if not exists
    if not frappe.db.exists("DMKTKT Settings"):
        doc = frappe.new_doc("DMKTKT Settings")
        doc.base_salary = 2340000
        doc.bhxh_rate = 17.5
        doc.bhyt_rate = 3
        doc.bhtn_rate = 1
        doc.kpcd_rate = 2
        doc.working_days_per_year = 260
        doc.working_hours_per_day = 8
        doc.overhead_rate = 15
        doc.equipment_maintenance_rate = 5
        doc.hospital_grade = "Hạng I"
        doc.hospital_type = "Công lập"
        doc.save(ignore_permissions=True)
    
    frappe.db.commit()
