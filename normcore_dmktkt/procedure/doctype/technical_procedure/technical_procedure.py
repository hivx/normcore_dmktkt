import frappe
from frappe.model.document import Document

class TechnicalProcedure(Document):
    def validate(self):
        self.calculate_totals_internal()
        self._calculate_step_costs()

    def calculate_totals_internal(self):
        self.total_steps = len(self.steps) if self.steps else 0
        total_time = 0
        for step in (self.steps or []):
            total_time += step.time_minutes or 0
        self.total_time_minutes = total_time

    def _calculate_step_costs(self):
        for step in (self.steps or []):
            for staff in (step.staff_items or []):
                staff.total_cost = (staff.quantity or 0) * (staff.time_minutes or 0) * (staff.cost_per_minute or 0)
            for cons in (step.consumable_items or []):
                cons.total_cost = (cons.quantity or 0) * (cons.unit_price or 0)
            for equip in (step.equipment_items or []):
                equip.total_cost = (equip.usage_minutes or 0) * ((equip.depreciation_per_min or 0) + (equip.maintenance_per_min or 0))


def calculate_totals(doc, method=None):
    doc.calculate_totals_internal()
    doc._calculate_step_costs()
