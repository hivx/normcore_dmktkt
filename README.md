# NormCore ĐMKTKT — Phần mềm Xây dựng Định mức KTKT Dịch vụ Y tế

## Tổng quan
Phần mềm hỗ trợ bệnh viện (công lập và tư nhân) xây dựng Định mức Kinh tế Kỹ thuật cho dịch vụ y tế theo Thông tư 21/2024/TT-BYT, TT 37/2018/TT-BYT, TT 19/2024/TT-BYT.

## Cài đặt
```bash
cd frappe-bench
bench get-app normcore_dmktkt [git-url-or-path]
bench --site [site] install-app normcore_dmktkt
bench --site [site] migrate
bench build --app normcore_dmktkt
```

## Modules
- **Master Data**: Danh mục DVKT, nhân sự, vật tư, hóa chất, thiết bị
- **Procedure**: Quy trình kỹ thuật (SOP)
- **Norm**: Phiếu ĐMKTKT (DocType chính)
- **Costing**: Tính giá thành, mô phỏng kịch bản
- **Legal Doc**: Quản lý văn bản pháp lý
- **Report**: Báo cáo tổng hợp, dashboard

## DocTypes chính
| DocType | Module | Mô tả |
|---------|--------|-------|
| DMKTKT Settings | Master Data | Tham số hệ thống (Single) |
| Medical Service | Master Data | Danh mục DVKT |
| Staff Position | Master Data | Chức danh nhân sự + chi phí/phút |
| Consumable Item | Master Data | Vật tư tiêu hao |
| Reagent | Master Data | Hóa chất/sinh phẩm |
| Medical Equipment | Master Data | Thiết bị y tế + khấu hao/phút |
| Technical Procedure | Procedure | Quy trình kỹ thuật (Submittable) |
| Norm Sheet | Norm | Phiếu ĐMKTKT (Submittable + Workflow) |
| Legal Document | Legal Doc | Văn bản pháp lý |

## Công nghệ
- Frappe Framework v15
- Python 3.10+, MariaDB 10.6+, Redis 6+, Node.js 18+
