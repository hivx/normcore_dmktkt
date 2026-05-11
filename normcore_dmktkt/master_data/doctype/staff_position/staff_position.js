frappe.ui.form.on("Staff Position", {
    salary_coefficient(frm) { frm.trigger("calculate_preview"); },
    position_allowance_rate(frm) { frm.trigger("calculate_preview"); },
    hazard_allowance_rate(frm) { frm.trigger("calculate_preview"); },
    calculate_preview(frm) {
        if (frm.doc.salary_coefficient > 0) {
            frm.dirty();
        }
    }
});
