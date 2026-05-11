import frappe
from frappe.model.document import Document

class MedicalService(Document):
    def validate(self):
        if self.service_code:
            self.service_code = self.service_code.strip().upper()
