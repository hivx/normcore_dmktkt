import frappe
from frappe import _

@frappe.whitelist()
def populate_from_procedure(norm_sheet, procedure):
    """Nạp dữ liệu từ Technical Procedure vào Norm Sheet"""
    ns = frappe.get_doc("Norm Sheet", norm_sheet)
    proc = frappe.get_doc("Technical Procedure", procedure)
    
    # Clear existing items
    ns.labor_items = []
    ns.material_items = []
    ns.reagent_items = []
    ns.equipment_items = []
    
    # Aggregate from all steps
    labor_map = {}  # staff_position -> {quantity, time}
    material_map = {}  # consumable_item -> {quantity, uom, unit_price}
    reagent_map = {}  # reagent -> {quantity, uom}
    equipment_map = {}  # equipment -> {usage_minutes}
    
    for step in proc.steps:
        for staff in (step.staff_items or []):
            key = staff.staff_position
            if key in labor_map:
                labor_map[key]["time_minutes"] += staff.time_minutes or 0
            else:
                labor_map[key] = {
                    "staff_position": staff.staff_position,
                    "quantity": staff.quantity or 1,
                    "time_minutes": staff.time_minutes or 0,
                }
        
        for cons in (step.consumable_items or []):
            key = cons.consumable_item
            if key in material_map:
                material_map[key]["quantity"] += cons.quantity or 0
            else:
                material_map[key] = {
                    "consumable_item": cons.consumable_item,
                    "quantity": cons.quantity or 0,
                }
        
        for equip in (step.equipment_items or []):
            key = equip.equipment
            if key in equipment_map:
                equipment_map[key]["usage_minutes"] += equip.usage_minutes or 0
            else:
                equipment_map[key] = {
                    "equipment": equip.equipment,
                    "usage_minutes": equip.usage_minutes or 0,
                }
    
    # Add to Norm Sheet
    for data in labor_map.values():
        ns.append("labor_items", data)
    for data in material_map.values():
        ns.append("material_items", data)
    for data in equipment_map.values():
        ns.append("equipment_items", data)
    
    ns.save()
    return {"status": "success", "message": _("Đã nạp dữ liệu từ quy trình")}


@frappe.whitelist()
def batch_recalculate(filters=None, apply=False):
    """Tính lại giá thành hàng loạt"""
    import json
    if isinstance(filters, str):
        filters = json.loads(filters)
    
    norm_sheets = frappe.get_all("Norm Sheet", filters=filters or {}, fields=["name", "total_cost"])
    results = []
    
    for ns_data in norm_sheets:
        doc = frappe.get_doc("Norm Sheet", ns_data.name)
        old_cost = doc.total_cost or 0
        doc.calculate_all()
        new_cost = doc.total_cost or 0
        
        if apply:
            doc.save()
        
        results.append({
            "name": doc.name,
            "old_cost": old_cost,
            "new_cost": new_cost,
            "difference": new_cost - old_cost,
        })
    
    if apply:
        frappe.db.commit()
    
    return {"status": "success", "count": len(results), "results": results}


@frappe.whitelist()
def get_cost_comparison(filters=None):
    """Lấy bảng so sánh giá thành vs BHYT"""
    import json
    if isinstance(filters, str):
        filters = json.loads(filters)
    
    norm_sheets = frappe.get_all("Norm Sheet",
        filters=dict(docstatus=1, **(filters or {})),
        fields=["name", "medical_service", "service_name", "service_group",
                "total_cost", "bhyt_price", "price_difference", "price_difference_pct", "profit_status"],
        order_by="service_group, service_name"
    )
    
    summary = {"total": len(norm_sheets), "profit": 0, "loss": 0, "breakeven": 0}
    for ns in norm_sheets:
        if ns.profit_status == "Lãi": summary["profit"] += 1
        elif ns.profit_status == "Lỗ": summary["loss"] += 1
        else: summary["breakeven"] += 1
    
    return {"data": norm_sheets, "summary": summary}


@frappe.whitelist()
def dashboard_data():
    """Dữ liệu cho Dashboard tổng quan"""
    total_services = frappe.db.count("Medical Service", {"is_active": 1})
    total_norms = frappe.db.count("Norm Sheet", {"docstatus": 1})
    pending = frappe.db.count("Norm Sheet", {"docstatus": 0, "workflow_state": ["in", ["Submitted", "Reviewed"]]})
    
    profit_loss = frappe.db.sql("""
        SELECT profit_status, COUNT(*) as cnt, AVG(price_difference_pct) as avg_diff
        FROM `tabNorm Sheet`
        WHERE docstatus = 1 AND profit_status != ""
        GROUP BY profit_status
    """, as_dict=True)
    
    by_group = frappe.db.sql("""
        SELECT service_group, COUNT(*) as cnt, AVG(total_cost) as avg_cost
        FROM `tabNorm Sheet`
        WHERE docstatus = 1
        GROUP BY service_group
        ORDER BY cnt DESC
    """, as_dict=True)
    
    return {
        "total_services": total_services,
        "total_norms": total_norms,
        "completion_pct": round(total_norms / total_services * 100, 1) if total_services > 0 else 0,
        "pending_approval": pending,
        "profit_loss": profit_loss,
        "by_group": by_group,
    }
