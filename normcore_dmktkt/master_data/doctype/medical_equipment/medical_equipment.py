import frappe
from frappe.model.document import Document

class MedicalEquipment(Document):
    def validate(self):
        self.calculate_depreciation_internal()

    def calculate_depreciation_internal(self):
        settings = frappe.get_single("DMKTKT Settings")
        days = settings.working_days_per_year or 260
        hours = settings.working_hours_per_day or 8
        maint_rate = (settings.equipment_maintenance_rate or 0) / 100
        minutes_per_year = days * hours * 60

        if self.is_fully_depreciated:
            self.depreciation_per_minute = 0
        elif self.original_cost and self.depreciation_years and self.depreciation_years > 0:
            total_minutes = self.depreciation_years * minutes_per_year
            self.depreciation_per_minute = self.original_cost / total_minutes if total_minutes > 0 else 0
        else:
            self.depreciation_per_minute = 0

        if self.original_cost and minutes_per_year > 0:
            self.maintenance_per_minute = (self.original_cost * maint_rate) / minutes_per_year
        else:
            self.maintenance_per_minute = 0


def calculate_depreciation(doc, method=None):
    doc.calculate_depreciation_internal()
