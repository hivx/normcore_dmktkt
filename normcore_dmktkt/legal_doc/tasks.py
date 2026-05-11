import frappe
from frappe.utils import today, add_days

def check_legal_document_expiry():
    """Kiểm tra VB pháp lý sắp/đã hết hiệu lực"""
    upcoming = frappe.get_all("Legal Document",
        filters={"status": "Còn hiệu lực", "effective_date": ["<=", add_days(today(), 30)]},
        fields=["name", "document_number", "document_name", "effective_date"]
    )
    if upcoming:
        admins = frappe.get_all("Has Role", filters={"role": "System Manager"}, fields=["parent"])
        for admin in admins:
            frappe.sendmail(
                recipients=[admin.parent],
                subject="Cảnh báo: Văn bản pháp lý sắp hết hiệu lực",
                message=f"Có {len(upcoming)} văn bản pháp lý cần kiểm tra hiệu lực."
            )
