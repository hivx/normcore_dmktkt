import frappe
from frappe.model.document import Document

class LegalDocument(Document):
    def validate(self):
        if self.status == "Đã thay thế" and not self.replaced_by:
            frappe.throw("Vui lòng chọn văn bản thay thế khi trạng thái là 'Đã thay thế'")
