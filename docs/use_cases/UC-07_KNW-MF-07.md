# UC-07: Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết (`KNW-MF-07` / `KNW-AI-02`)

## 1. Thông tin chung
- **Mã Use Case:** UC-07
- **Luồng nghiệp vụ:** `KNW-MF-07` (Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết)
- **Yêu cầu chức năng:** `KNW-FR-07`, `KNW-AI-02-RQ-01..10`
- **Tiêu chí nghiệm thu:** `KNW-AC-07`
- **Liên kết tích hợp:** `KNW-MF-01` (Tạo bài nháp có cấu trúc), `KNW-MF-02` (Rà soát & duyệt công bố)
- **Tác nhân chính:** Author / Editor (Tác giả, Biên tập viên / Người duyệt tri thức có quyền)
- **Hệ thống liên quan:** Odoo Knowledge System (`erp_knowledge_student`), Local AI Service (`Qwen/Qwen2.5-1.5B-Instruct` 4-bit/GGUF chạy nội bộ `LOCAL-01`)

## 2. Kích hoạt & Điều kiện
- **Kích hoạt (Trigger):** Author/Editor yêu cầu gợi ý tạo bài tri thức từ một hồ sơ/ticket/case đã giải quyết tại màn hình `KNW-MF-01` hoặc `KNW-MF-02` (hoặc batch theo lịch/phạm vi đã duyệt).
- **Tiền điều kiện (Preconditions):**
  1. Hồ sơ nguồn (ticket/case) đã ở trạng thái **đóng và có xác nhận** (`resolved/closed` & confirmed).
  2. Người dùng có quyền đọc hồ sơ nguồn và quyền tạo đề xuất trong đúng `company_id`.
  3. Gate G0/G1 đã chốt; model nội bộ qua Gate G2 và có checkpoint hợp lệ (`LOCAL-01`).
  4. Dữ liệu đầu vào đáp ứng schema và `cutoff` đã khóa trong `docs/experiment_protocol.md`.
- **Hậu điều kiện (Postconditions):**
  - Có kết quả đề xuất ở một trong các trạng thái: `proposed`, `abstained`, `failed`, `expired`, hoặc quyết định `accepted` / `rejected` có truy vết đầy đủ.
  - Khi `accepted`: hệ thống tạo **bản nháp** theo `KNW-MF-01` (giữ `source spans` & `citations`), **không tự động công bố**.
  - Không thay đổi chứng từ gốc khi model lỗi hoặc người dùng chưa chấp nhận.

## 3. Luồng chính (Main Success Scenario)
1. **Chọn hồ sơ & xác minh quyền:** Author/Editor chọn ticket/case đã đóng có xác nhận và yêu cầu tạo đề xuất bài tri thức.
2. **Kiểm tra trạng thái & chốt snapshot:** Odoo Knowledge System kiểm tra quyền trên server (không dùng `sudo()` bỏ qua ACL), xác nhận case đã đóng và chốt `input_snapshot` bất biến kèm `source_version` và `cutoff`.
3. **Ẩn PII trước suy luận:** Odoo thực hiện kiểm tra schema và ẩn thông tin định danh cá nhân (PII: email, SĐT, CCCD, token...) cho dữ liệu nguồn.
4. **Tạo job nền & chống trùng:** Hệ thống tạo bản ghi `prediction_request` với `idempotency_key`, `model_version`, đưa job vào queue nội bộ và trả mã theo dõi cho người dùng.
5. **Hậu kiểm quyền & gọi Local AI:** Worker kiểm tra lại quyền và phiên bản nguồn hiện hành, sau đó gọi Local AI Service (`Qwen/Qwen2.5-1.5B-Instruct` đã fine-tune/LoRA).
6. **Sinh cấu trúc 4 phần & truy vết:** Local AI sinh bài nháp theo cấu trúc chuẩn **4 phần** (*Vấn đề – Điều kiện – Cách xử lý – Giới hạn*), kèm `source spans`, `citations.quote` (đã ẩn PII ở cả bài nháp và `citations.quote`), `redaction_report` và mức độ tin cậy (`confidence/uncertainty`).
7. **Validate output & lưu đề xuất:** Odoo validate JSON schema, đối chiếu ngưỡng đã khóa; lưu đề xuất trạng thái `proposed` (giữ tách biệt khỏi bảng bài viết chính).
8. **Review của con người:** Hệ thống hiển thị song song hồ sơ gốc, bài nháp đề xuất, `citations`, `redaction_report` và cảnh báo thiếu bước (nếu có).
9. **Chấp nhận tạo bản nháp (`MF-01`):** Author/Editor nhấn **Chấp nhận**. Odoo kiểm tra lại quyền, phiên bản nguồn (`expected_version`) và tạo một bài viết ở trạng thái **Draft** theo đúng `KNW-MF-01` (không tự công bố).

## 4. Nhánh thay thế & Ngoại lệ (Alternative & Exception Flows)
- **E1 — Thiếu căn cứ / Nguồn mâu thuẫn (`abstained`):**
  - Nếu hồ sơ thiếu bước xử lý đã xác nhận, nguyên nhân chưa xác định hoặc tài liệu nguồn mâu thuẫn: Local AI / validator trả trạng thái `abstained` kèm lý do và cảnh báo cụ thể, không bịa nội dung.
- **E2 — Model timeout / down / OOM (`failed`):**
  - Nếu Local AI Service quá thời gian chờ hoặc ngừng hoạt động: job chuyển sang `failed` có mã lỗi/mã theo dõi và cho phép retry chống trùng. Luồng biên soạn thủ công `KNW-MF-01` vẫn hoạt động bình thường.
- **E3 — Nguồn / Quyền thay đổi giữa chừng (`expired`):**
  - Nếu tài liệu nguồn đổi phiên bản hoặc quyền người dùng bị thu hồi khi job đang chạy/chờ duyệt (`SYS-02`): đề xuất cũ bị đánh dấu `expired` và chặn nút **Chấp nhận**.
- **E4 — Người dùng từ chối (`rejected`):**
  - Author/Editor từ chối đề xuất và bắt buộc nhập **lý do từ chối**. Hệ thống lưu vết quyết định; feedback chỉ được đưa vào dataset phiên bản sau khi review.
- **E5 — Xử lý đồng thời / Retry trùng:**
  - Hai request cùng `idempotency_key` hoặc hai người chấp nhận cùng lúc chỉ tạo duy nhất 1 bản nháp; người còn lại nhận thông báo `conflict` hoặc kết quả đã áp.

## 5. Yêu cầu bảo mật & Dữ liệu
- Bắt buộc ẩn PII ở cả nội dung bài nháp lẫn trường `citations.quote`.
- Giữ nguyên chuẩn offset **UTF-8 NFC** khi đối chiếu `source spans`.
- Mọi model chạy 100% nội bộ (`LOCAL-01`), không gửi hồ sơ/ticket ra API bên thứ ba.
