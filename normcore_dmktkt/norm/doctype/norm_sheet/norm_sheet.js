frappe.ui.form.on("Norm Sheet", {
    refresh(frm) {
        // Auto-populate from Technical Procedure
        if (frm.doc.technical_procedure && !frm.doc.labor_items?.length) {
            frm.add_custom_button(__("Nạp từ Quy trình"), () => {
                frappe.call({
                    method: "normcore_dmktkt.api.norm_api.populate_from_procedure",
                    args: { norm_sheet: frm.doc.name, procedure: frm.doc.technical_procedure },
                    callback(r) {
                        if (!r.exc) {
                            frm.reload_doc();
                            frappe.show_alert({message: __("Đã nạp dữ liệu từ quy trình"), indicator: "green"});
                        }
                    }
                });
            });
        }

        // Cost structure chart
        if (frm.doc.total_cost > 0) {
            frm.dashboard.add_comment(__(`Giá thành: ${format_currency(frm.doc.total_cost)} | ` +
                `BHYT: ${format_currency(frm.doc.bhyt_price || 0)} | ` +
                `Chênh lệch: ${format_currency(frm.doc.price_difference || 0)}`
            ));
        }
    },

    overhead_method(frm) {
        frm.toggle_display("overhead_rate", frm.doc.overhead_method === "Theo tỷ lệ %");
        frm.toggle_display("overhead_items", frm.doc.overhead_method !== "Theo tỷ lệ %");
    },

    technical_procedure(frm) {
        if (frm.doc.technical_procedure) {
            frappe.model.with_doc("Technical Procedure", frm.doc.technical_procedure, () => {
                let proc = frappe.model.get_doc("Technical Procedure", frm.doc.technical_procedure);
                if (proc) {
                    frm.set_value("department", proc.department);
                }
            });
        }
    }
});
