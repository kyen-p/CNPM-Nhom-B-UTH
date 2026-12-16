# CNPM-Nhom-B-UTH — Odoo 19.0 Knowledge Module

Đồ án môn **Công nghệ phần mềm** — **Nhóm B (UTH)**  
Phân hệ: **Knowledge (Kho tri thức nội bộ)** · Add-on: `custom_addons/erp_knowledge_student` · Baseline: **Odoo 19.0 Community + PostgreSQL 15**.

## Phạm vi triển khai

- **5 luồng nghiệp vụ nền (`KNW-MF-01..05`) & 5 hợp đồng (`KNW-RQ-CORE-01..05`):** Soạn bài có cấu trúc, duyệt công bố (chống version conflict), tìm & đọc theo quyền/phiên bản, quản lý lịch sử phiên bản & đối chiếu diff/restore, phân loại/liên kết/lưu trữ.
- **2 chức năng AI tự huấn luyện chạy 100% nội bộ (`LOCAL-01..03`, không gọi API ngoài):**
  - `KNW-AI-01`: Tìm tri thức theo câu hỏi có phiên bản và quyền.
  - `KNW-AI-02`: Tạo đề xuất bản nháp bài tri thức từ hồ sơ đã giải quyết (có groundedness & ẩn PII).

## Quy trình làm việc nhóm (Jira ↔ GitHub)

- Quản lý Sprint & Task tại Jira Space **Odoo19** (Key: `OD`).
- Quy ước Branch: `<type>/OD-<id>-<mo-ta-ngan>` (vd: `chore/OD-7-init-repo-workflow`).
- Quy ước Commit: `<type>(<scope>): [OD-<id>] <mo ta ngan gon>`.
- Mọi thành viên tạo Pull Request điền đủ `.github/PULL_REQUEST_TEMPLATE.md`; chỉ **Leader** review và merge vào `main`.
