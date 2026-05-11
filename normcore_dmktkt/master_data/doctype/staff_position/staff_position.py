import frappe
from frappe.model.document import Document

class StaffPosition(Document):
    def validate(self):
        self.calculate_costs()

    def calculate_costs(self):
        settings = frappe.get_single("DMKTKT Settings")
        base_salary = settings.base_salary or 0
        insurance_rate = (
            (settings.bhxh_rate or 0) + (settings.bhyt_rate or 0) +
            (settings.bhtn_rate or 0) + (settings.kpcd_rate or 0)
        ) / 100
        allowance_rate = ((self.position_allowance_rate or 0) + (self.hazard_allowance_rate or 0)) / 100
        minutes_per_year = (settings.working_days_per_year or 260) * (settings.working_hours_per_day or 8) * 60

        if minutes_per_year <= 0:
            frappe.throw("Số phút làm việc/năm phải > 0. Kiểm tra DMKTKT Settings.")

        monthly_salary = base_salary * (self.salary_coefficient or 0)
        yearly_salary = monthly_salary * 12 * (1 + allowance_rate) * (1 + insurance_rate)
        resp_allowance_yearly = base_salary * (self.responsibility_allowance or 0) * 12

        total_yearly = yearly_salary + resp_allowance_yearly
        self.cost_per_minute = total_yearly / minutes_per_year
        self.cost_per_hour = self.cost_per_minute * 60
        self.monthly_salary = monthly_salary


def calculate_cost_per_minute(doc, method=None):
    doc.calculate_costs()
