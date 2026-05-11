import frappe
from frappe.model.document import Document

class NormSheet(Document):
    def validate(self):
        self.calculate_all()

    def calculate_all(self):
        self._calc_labor()
        self._calc_material()
        self._calc_reagent()
        self._calc_equipment()
        self._calc_overhead()
        self._calc_summary()

    def _calc_labor(self):
        total = 0
        factor = self.complexity_factor or 1.0
        for row in (self.labor_items or []):
            row.total_cost = (row.quantity or 0) * (row.time_minutes or 0) * (row.cost_per_minute or 0) * factor
            total += row.total_cost
        self.total_labor_cost = total

    def _calc_material(self):
        total = 0
        for row in (self.material_items or []):
            row.total_cost = (row.quantity or 0) * (row.unit_price or 0)
            total += row.total_cost
        self.total_material_cost = total

    def _calc_reagent(self):
        total = 0
        for row in (self.reagent_items or []):
            # Get unit price based on UOM
            if row.uom == "test":
                reagent_doc = frappe.get_cached_doc("Reagent", row.reagent) if row.reagent else None
                row.unit_price = reagent_doc.price_per_test if reagent_doc else 0
            elif row.uom == "ml":
                reagent_doc = frappe.get_cached_doc("Reagent", row.reagent) if row.reagent else None
                row.unit_price = reagent_doc.price_per_ml if reagent_doc else 0
            wastage_mult = 1 + (row.wastage_rate or 0) / 100
            row.total_cost = (row.quantity or 0) * (row.unit_price or 0) * wastage_mult
            total += row.total_cost
        self.total_reagent_cost = total

    def _calc_equipment(self):
        total = 0
        for row in (self.equipment_items or []):
            row.total_cost = (row.usage_minutes or 0) * ((row.depreciation_per_min or 0) + (row.maintenance_per_min or 0))
            total += row.total_cost
        self.total_equipment_cost = total

    def _calc_overhead(self):
        direct = (self.total_labor_cost or 0) + (self.total_material_cost or 0) + \
                 (self.total_reagent_cost or 0) + (self.total_equipment_cost or 0)
        if self.overhead_method == "Theo tỷ lệ %":
            rate = self.overhead_rate or 0
            if not rate:
                settings = frappe.get_single("DMKTKT Settings")
                rate = settings.overhead_rate or 0
                self.overhead_rate = rate
            self.total_overhead_cost = direct * rate / 100
        elif self.overhead_method == "Chi tiết":
            total = 0
            for row in (self.overhead_items or []):
                total += row.amount or 0
            self.total_overhead_cost = total
        else:
            # Fixed amount from overhead_items
            total = 0
            for row in (self.overhead_items or []):
                total += row.amount or 0
            self.total_overhead_cost = total

    def _calc_summary(self):
        self.total_direct_cost = (self.total_labor_cost or 0) + (self.total_material_cost or 0) + \
                                  (self.total_reagent_cost or 0) + (self.total_equipment_cost or 0)
        self.total_cost = self.total_direct_cost + (self.total_overhead_cost or 0)

        bhyt = self.bhyt_price or 0
        if bhyt > 0:
            self.price_difference = bhyt - self.total_cost
            self.price_difference_pct = (self.price_difference / bhyt) * 100
            if self.price_difference > bhyt * 0.05:
                self.profit_status = "Lãi"
            elif self.price_difference < -bhyt * 0.05:
                self.profit_status = "Lỗ"
            else:
                self.profit_status = "Hòa vốn"
        else:
            self.price_difference = 0
            self.price_difference_pct = 0
            self.profit_status = ""


def calculate_totals(doc, method=None):
    doc.calculate_all()

def on_norm_sheet_submit(doc, method=None):
    frappe.msgprint(f"Phiếu ĐMKTKT {doc.name} đã được trình duyệt.", alert=True)

def on_norm_sheet_cancel(doc, method=None):
    frappe.msgprint(f"Phiếu ĐMKTKT {doc.name} đã bị hủy.", alert=True)
