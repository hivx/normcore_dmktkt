import frappe
from frappe.model.document import Document

class Reagent(Document):
    def validate(self):
        self.calculate_unit_prices_internal()

    def calculate_unit_prices_internal(self):
        if self.price_per_package and self.price_per_package > 0:
            if self.tests_per_package and self.tests_per_package > 0:
                self.price_per_test = self.price_per_package / self.tests_per_package
            if self.volume_per_package and self.volume_per_package > 0:
                self.price_per_ml = self.price_per_package / self.volume_per_package


def calculate_unit_prices(doc, method=None):
    doc.calculate_unit_prices_internal()
