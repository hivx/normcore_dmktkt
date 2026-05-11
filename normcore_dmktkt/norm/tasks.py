import frappe

def generate_pending_approval_summary():
    """Gửi tổng hợp ĐMKTKT chờ duyệt"""
    pending = frappe.get_all("Norm Sheet",
        filters={"docstatus": 0, "workflow_state": ["in", ["Submitted", "Reviewed"]]},
        fields=["name", "service_name", "department", "workflow_state", "preparation_date"]
    )
    if not pending:
        return
    
    directors = frappe.get_all("Has Role", filters={"role": "Healthcare Administrator"}, fields=["parent"])
    for d in directors:
        frappe.sendmail(
            recipients=[d.parent],
            subject=f"Tổng hợp: {len(pending)} phiếu ĐMKTKT chờ duyệt",
            message=f"Hiện có {len(pending)} phiếu ĐMKTKT đang chờ phê duyệt."
        )
