frappe.ui.form.on("Medical Service", {
    refresh(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__("Xem ĐMKTKT"), () => {
                frappe.set_route("List", "Norm Sheet", {medical_service: frm.doc.name});
            });
            frm.add_custom_button(__("Tạo ĐMKTKT mới"), () => {
                frappe.new_doc("Norm Sheet", {medical_service: frm.doc.name});
            }, __("Tạo mới"));
        }
    }
});
