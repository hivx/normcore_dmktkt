frappe.ui.form.on("Technical Procedure", {
    refresh(frm) {
        if (!frm.is_new() && frm.doc.docstatus === 1) {
            frm.add_custom_button(__("Tạo Phiếu ĐMKTKT"), () => {
                frappe.new_doc("Norm Sheet", {
                    medical_service: frm.doc.medical_service,
                    technical_procedure: frm.doc.name
                });
            });
        }
    }
});

frappe.ui.form.on("Procedure Step", {
    time_minutes(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        // Auto set time for staff items
        (row.staff_items || []).forEach(s => { s.time_minutes = row.time_minutes; });
        (row.equipment_items || []).forEach(e => { e.usage_minutes = row.time_minutes; });
        frm.refresh_fields();
    }
});
