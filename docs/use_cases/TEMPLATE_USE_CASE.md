# TEMPLATE ĐẶC TẢ USE CASE & SWIMLANES — PHÂN HỆ KNOWLEDGE

> **Hướng dẫn sử dụng cho Nhóm B (UTH):**
> Mỗi thành viên sao chép phần **Khung đặc tả chuẩn (Mục 3)** bên dưới thành file riêng `docs/use_cases/UC-0X_KNW-MF-0X.md` ứng với Main Flow được phân công trong `OD Sprint 2`, đồng thời vẽ sơ đồ tương ứng bằng **Draw.io** trong `docs/diagrams/`.

---

## 1. Quy ước File, Công cụ & Chuẩn đồng bộ của Nhóm B

### 1.1. Bảng phân công 7 Main Flows & Đường dẫn chuẩn

| Mã UC | Mã luồng | Tên Main Flow | Phụ trách | File đặc tả Markdown | File sơ đồ Swimlanes (Draw.io + PNG) |
| :---: | :---: | :--- | :--- | :--- | :--- |
| `UC-01` | `KNW-MF-01` | Soạn bài tri thức có cấu trúc | Phan Tấn Phát | `docs/use_cases/UC-01_KNW-MF-01.md` | `docs/diagrams/SWIMLANE_KNW-MF-01.drawio` (+ `.png`) |
| `UC-02` | `KNW-MF-02` | Rà soát và duyệt công bố bài | Nguyễn Hữu Huy | `docs/use_cases/UC-02_KNW-MF-02.md` | `docs/diagrams/SWIMLANE_KNW-MF-02.drawio` (+ `.png`) |
| `UC-03` | `KNW-MF-03` | Tìm và đọc tri thức nội bộ | Thủy Nguyễn | `docs/use_cases/UC-03_KNW-MF-03.md` | `docs/diagrams/SWIMLANE_KNW-MF-03.drawio` (+ `.png`) |
| `UC-04` | `KNW-MF-04` | Cập nhật và đối chiếu phiên bản bài | Phan Tấn Phát | `docs/use_cases/UC-04_KNW-MF-04.md` | `docs/diagrams/SWIMLANE_KNW-MF-04.drawio` (+ `.png`) |
| `UC-05` | `KNW-MF-05` | Liên kết, phân loại và lưu trữ tri thức | Kim Yến | `docs/use_cases/UC-05_KNW-MF-05.md` | `docs/diagrams/SWIMLANE_KNW-MF-05.drawio` (+ `.png`) |
| `UC-06` | `KNW-MF-06` | Tìm tri thức theo câu hỏi AI có phiên bản & quyền (`KNW-AI-01`) | Quân Hoàng | `docs/use_cases/UC-06_KNW-MF-06.md` | `docs/diagrams/SWIMLANE_KNW-MF-06.drawio` (+ `.png`) |
| `UC-07` | `KNW-MF-07` | Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết (`KNW-AI-02`) | Trần Mỹ Tâm | `docs/use_cases/UC-07_KNW-MF-07.md` | `docs/diagrams/SWIMLANE_KNW-MF-07.drawio` (+ `.png`) |

- **Sơ đồ Use Case tổng quan chung cả nhóm:** `docs/diagrams/USE_CASE_OVERVIEW.drawio` (+ `.png`).

### 1.2. Chuẩn tên Actor & Làn (Swimlanes) bắt buộc
Nhất quán 100% với `docs/ROLE_MATRIX.md`, `docs/DATA_DICTIONARY.md` và `docs/SWD.md` (không tự đặt tên như `Admin`, `User`, `Server`):

| Tên làn chuẩn trên Draw.io | Ý nghĩa & Phạm vi | Áp dụng ở Main Flow |
| :--- | :--- | :--- |
| `Reader` | Nhóm `group_knowledge_reader` — tìm, đọc bài đã công bố, gửi phản hồi, dùng tìm kiếm AI và xem/yêu cầu đề xuất AI-02 khi có quyền độc lập với source case | `MF-03`, `MF-06`, `MF-07` *(yêu cầu/xem/từ chối)* |
| `Author` | Nhóm `group_knowledge_author` (kế thừa `Reader`) — soạn nháp, cập nhật revision, gửi duyệt, đề nghị lưu trữ | `MF-01`, `MF-02`, `MF-04`, `MF-07` |
| `Editor / Approver` | Nhóm `group_knowledge_editor` (kế thừa `Author`) — nhận duyệt, quyết định duyệt/từ chối, phân loại, lưu trữ | `MF-02`, `MF-04`, `MF-05`, `MF-07` |
| `Manager` | Nhóm `group_knowledge_manager` (kế thừa `Editor`) — quản trị danh mục, điều phối người duyệt (không tự đọc bài Private người khác) | `MF-02` *(điều phối)*, `MF-05` |
| `Odoo Knowledge System` | Hệ thống Odoo 19 (`erp_knowledge_student`) — kiểm tra ACL/multi-company, validate, snapshot, lưu DB, audit log | Tất cả `MF-01..07` |
| `Local AI Index` | Chỉ mục tìm kiếm nội bộ cho bài hiện hành đã công bố (loại bài `archived`/`draft`/`private`) | `MF-05` |
| `Local AI Service` | Dịch vụ AI tự huấn luyện chạy nội bộ `internal_net` (`LOCAL-01..03`: `e5-small` cho `AI-01`, `Qwen2.5-1.5B` cho `AI-02`) | `MF-06`, `MF-07` |

### 1.3. Quy chuẩn vẽ & xuất file trên Draw.io
1. **Công cụ:** `https://app.diagrams.net` hoặc extension **Draw.io Integration** trên VS Code.
2. **Định dạng nộp Git:** Bắt buộc commit **đủ cả 2 file** `.drawio` (file nguồn XML chưa nén để cả nhóm sửa được) và `.png` (nền trắng, độ phân giải/zoom `200%` để nhúng vào Markdown và báo cáo Word).
3. **Ký hiệu UML Activity / Swimlane chuẩn:**
   - **Điểm bắt đầu (Start):** Hình tròn đen đặc.
   - **Điểm kết thúc (End):** Hình tròn viền đen có chấm tròn đen bên trong.
   - **Hoạt động (Action/Step):** Hình chữ nhật bo góc, đánh số khớp với bước trong mục Luồng chính/Thay thế.
   - **Điểm rẽ nhánh (Decision):** Hình thoi, ghi rõ điều kiện `[Có / Hợp lệ]` và `[Không / Lỗi]` trên từng mũi tên ra.
4. **Bảng màu thống nhất (đồng bộ với `USE_CASE_OVERVIEW` & `SWIMLANE_KNW-MF-02`):**
   - **Xanh dương (`#DBEAFE` / viền `#2563EB`):** Bước thuộc **Luồng chính (Main Flow)**.
   - **Vàng cam (`#FEF3C7` / viền `#D97706`):** Nhánh thuộc **Luồng thay thế (Alternative Flow — `A1, A2...`)** và **Decision**.
   - **Đỏ nhạt (`#FEE2E2` / viền `#DC2626`):** Nhánh thuộc **Luồng ngoại lệ / Lỗi bị chặn (Exception Flow — `E1, E2...`)**.
   - **Xanh lá (`#DCFCE7` / viền `#16A34A`):** Trạng thái hoàn tất / kết quả thành công.
   - **Tím nhạt (`#EDE9FE` / viền `#7C3AED`):** Bước xử lý của `Local AI Service` (chỉ dùng cho `MF-06`, `MF-07`).

---

## 2. Checklist tự kiểm tra trước khi mở Pull Request

- [ ] Lưu 100% file ở mã hóa **`UTF-8` không BOM**.
- [ ] Khớp 100% tên model (`erp.knowledge.*`), trạng thái và quy tắc phân quyền trong `docs/SRS.md`, `docs/ROLE_MATRIX.md`, `docs/DATA_DICTIONARY.md` và `docs/SWD.md`.
- [ ] Đủ **Luồng chính** (đánh số bước), **Luồng thay thế (`A1, A2...`)** và **Luồng ngoại lệ (`E1, E2...`)**, chỉ rõ **rẽ từ bước nào**.
- [ ] Sơ đồ Swimlane có đủ 2 file `.drawio` và `.png`; ảnh hiển thị đúng khi xem preview Markdown trên GitHub (không lỗi đường dẫn tương đối `../diagrams/...`).
- [ ] Gắn đúng mã Jira `OD-xx` (không có số 0 đứng trước) trong tên nhánh, commit và `Closes OD-xx` trong PR.

---

## 3. Khung Đặc tả Use Case chuẩn (Copy từ đây để tạo `UC-0X_KNW-MF-0X.md`)

```markdown
# UC-0X — [Tên Main Flow] (`KNW-MF-0X`)

## 1. Thông tin định danh & Truy vết

| Thuộc tính | Nội dung |
| :--- | :--- |
| **Mã Use Case** | `UC-0X` |
| **Tên Use Case** | [Tên đầy đủ của Main Flow] |
| **Ánh xạ yêu cầu** | `KNW-MF-0X` · `KNW-FR-0X` · `KNW-RQ-CORE-0X` *(hoặc `KNW-AI-0X-RQ-01..10`)* · `KNW-AC-0X` |
| **Người phụ trách** | [Họ và tên] (`@github-username`) |
| **Actor chính (Primary)** | [VD: `Author`, `Editor / Approver`] |
| **Actor phụ (Secondary)** | [VD: `Odoo Knowledge System`, `Manager`, `Local AI Service`] |
| **Kích hoạt (Trigger)** | [Hành động khởi phát quy trình] |
| **Tiền điều kiện (Preconditions)** | 1. Người dùng đã đăng nhập với nhóm quyền phù hợp trong cùng `company_id`.<br>2. [Điều kiện dữ liệu/trạng thái đầu vào]. |
| **Hậu điều kiện (Postconditions)** | - **Thành công:** [Trạng thái dữ liệu & audit log sau khi hoàn tất].<br>- **Thất bại / Từ chối:** [Dữ liệu gốc giữ nguyên an toàn, không rò rỉ thông tin]. |

---

## 2. Sơ đồ Use Case & Swimlanes

- **Sơ đồ Use Case tổng quan:** Xem [`USE_CASE_OVERVIEW.png`](../diagrams/USE_CASE_OVERVIEW.png) (`UC-0X`).
- **Sơ đồ Swimlane chi tiết (Draw.io):** [`SWIMLANE_KNW-MF-0X.drawio`](../diagrams/SWIMLANE_KNW-MF-0X.drawio)
- **Các làn sử dụng:** `[Lane 1]` \| `[Lane 2]` \| `[Lane 3]`

![Swimlane KNW-MF-0X](../diagrams/SWIMLANE_KNW-MF-0X.png)

---

## 3. Luồng chính (Main Flow / Basic Flow)

1. **[Actor]** ...
2. **[Odoo Knowledge System]** Kiểm tra quyền trên server (`ACL`, `Record Rules`, `company_id`) và tính hợp lệ dữ liệu ...
3. ...

---

## 4. Luồng thay thế (Alternative Flows)

### A1 — [Tên nhánh thay thế 1] *(Rẽ từ Bước X · Tham chiếu SRS `TH-xx`)*
1. **Điều kiện rẽ nhánh:** ...
2. **Xử lý hệ thống:** ...
3. **Kết quả / Điểm hội tụ:** Kết thúc ở trạng thái `...` hoặc quay lại Bước Y.

### A2 — [Tên nhánh thay thế 2] *(Rẽ từ Bước X · Tham chiếu SRS `TH-xx`)*
1. **Điều kiện rẽ nhánh:** ...
2. **Xử lý hệ thống:** ...
3. **Kết quả / Điểm hội tụ:** ...

---

## 5. Luồng ngoại lệ & Ca lỗi bắt buộc (Exception Flows)

### E1 — [Tên ngoại lệ bắt buộc 1] *(Rẽ từ Bước X · Tham chiếu SRS `TH-xx`)*
1. **Tình huống lỗi:** ...
2. **Xử lý hệ thống:** Chặn thao tác ở phía server, trả thông báo nêu rõ nguyên nhân và hành động tiếp theo; không làm sai lệch dữ liệu và không lộ metadata ngoài quyền.
3. **Trạng thái & Truy vết:** Giữ nguyên trạng thái an toàn trước đó; ghi `erp.knowledge.audit.log` nếu là hành động nhạy cảm.

---

## 6. Ràng buộc Dữ liệu, Model & Bảo mật liên quan

- **Models Odoo 19 tham gia:** `erp.knowledge....` *(khớp `docs/DATA_DICTIONARY.md`)*.
- **Chuyển đổi trạng thái:** `...` → `...` *(khớp `docs/SWD.md`)*.
- **Quy tắc bảo mật & phân quyền bắt buộc:** *(khớp `docs/ROLE_MATRIX.md` — không dùng `sudo()` để lách quyền, không xóa vật lý lịch sử, kiểm tra nguồn độc lập)*.

---

## 7. Tiêu chí chấp nhận & Kiểm chứng (`KNW-AC-0X`)

**Tiêu chí gốc (`KNW-AC-0X`):** [Trích nguyên văn tiêu chí trong `Knowledge/REQUIREMENTS.md`].

| Mã kiểm thử | Tình huống kiểm chứng | Nhánh tương ứng | Kết quả mong đợi |
| :--- | :--- | :---: | :--- |
| `TC-MF0X-01` | ... | Main Flow | ... |
| `TC-MF0X-02` | ... | `A1` / `E1` | ... |
```
