import frappe
from frappe.model.document import Document

class DMKTKTSettings(Document):
    def validate(self):
        if self.working_days_per_year <= 0:
            frappe.throw("Số ngày làm việc/năm phải > 0")
        if self.working_hours_per_day <= 0:
            frappe.throw("Số giờ làm việc/ngày phải > 0")

    @staticmethod
    def get_settings():
        return frappe.get_single("DMKTKT Settings")

    def get_total_insurance_rate(self):
        return (self.bhxh_rate or 0) + (self.bhyt_rate or 0) + (self.bhtn_rate or 0) + (self.kpcd_rate or 0)

    def get_minutes_per_year(self):
        return self.working_days_per_year * self.working_hours_per_day * 60
