import frappe
from frappe.model.document import Document
from frappe.utils import today

class ConsumableItem(Document):
    def validate(self):
        if self.unit_price and self.unit_price <= 0:
            frappe.throw("Đơn giá phải lớn hơn 0")
        if self.has_value_changed("unit_price"):
            self.last_price_update = today()
