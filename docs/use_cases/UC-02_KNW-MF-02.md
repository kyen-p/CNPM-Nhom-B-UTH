# UC-02 — Rà soát và duyệt công bố bài (`KNW-MF-02`)

## 1. Thông tin định danh & Truy vết

| Thuộc tính | Nội dung |
| :--- | :--- |
| **Mã Use Case** | `UC-02` |
| **Tên Use Case** | Rà soát và duyệt công bố bài tri thức |
| **Ánh xạ yêu cầu** | `KNW-MF-02` · `KNW-FR-02` · `KNW-RQ-CORE-02` · `KNW-AC-02` |
| **Tài liệu đối chiếu** | `Knowledge/REQUIREMENTS.md` (§6, §12) · `docs/SRS.md` (§6.2) · `docs/ROLE_MATRIX.md` (§1–4) · `docs/DATA_DICTIONARY.md` (§4, §5, §19.3, §19.4, §19.8) · `docs/SWD.md` (§3) |
| **Người phụ trách** | Nguyễn Hữu Huy (`@nguyenhuy1232006-collab`) — Jira `OD-14` |
| **Actor chính (Primary)** | `Author` (`group_knowledge_author`), `Editor / Approver` (`group_knowledge_editor`) |
| **Actor phụ (Secondary)** | `Odoo Knowledge System` (`erp_knowledge_student`), `Manager` (`group_knowledge_manager` — điều phối người phụ trách khi cần) |
| **Kích hoạt (Trigger)** | Tác giả hoàn thiện bài nháp và chọn **Gửi duyệt** để chia sẻ trong phạm vi `Department` hoặc `Company` (hoặc đề nghị thay đổi phạm vi bài đã công bố). |
| **Tiền điều kiện (Preconditions)** | 1. Người dùng đã đăng nhập, thuộc đúng `company_id` hợp lệ và có nhóm quyền `Author` (hoặc cao hơn) với quyền sở hữu/chịu trách nhiệm đối với bài viết.<br>2. Bài viết có ít nhất một phiên bản đề xuất (`erp.knowledge.article.version`) ở trạng thái `draft` đáp ứng thông tin tối thiểu và đã khai báo nguồn tham khảo cần thiết.<br>3. Hệ thống áp dụng quy trình **phê duyệt 1 cấp** qua hàng đợi chung (Editor/Approver tự nhận duyệt; tác giả không được tự chọn người duyệt và không được tự duyệt bài của mình). |
| **Hậu điều kiện (Postconditions)** | - **Nếu chấp thuận (`approved`):** Phiên bản đề xuất chuyển `approved` → `current` (bản `current` cũ nếu có chuyển thành `historical`), `erp.knowledge.article` ở trạng thái `published`, `erp.knowledge.review.request` chuyển `approved` kèm `reviewer_id`, `decided_at`, thời điểm công bố thực tế, chỉ mục tìm kiếm được cập nhật đúng phạm vi quyền và ghi nhận `erp.knowledge.audit.log`.<br>- **Nếu từ chối (`rejected`):** `erp.knowledge.review.request` và revision đề xuất chuyển `rejected` kèm `decision_reason`/góp ý; bản đã công bố trước đó (nếu có) vẫn tiếp tục phục vụ bình thường; bản chụp `submitted_snapshot` được bảo toàn để đối chiếu.<br>- **Nếu bị chặn do lỗi/xung đột:** Không công bố, không làm thay đổi phiên bản hiện hành, ghi nhận cảnh báo/audit log phù hợp. |

---

## 2. Sơ đồ Use Case & Swimlanes

- **Sơ đồ Use Case tổng quan:** Xem [`USE_CASE_OVERVIEW.png`](../diagrams/USE_CASE_OVERVIEW.png) (`UC-02` liên kết `<<include>>` với `UC-S1` kiểm tra ACL/Multi-company và `<<extend>>` với `UC-S2` xử lý xung đột phiên bản & chặn tự duyệt).
- **Sơ đồ Swimlane chi tiết (Draw.io):** [`SWIMLANE_KNW-MF-02.drawio`](../diagrams/SWIMLANE_KNW-MF-02.drawio)
- **Các làn sử dụng (trái → phải):** `Author` \| `Odoo Knowledge System` \| `Editor / Approver` *(vai trò hỗ trợ `Manager` thể hiện tại nhánh điều phối `A3 / TH-09`)*.

![Swimlane KNW-MF-02](../diagrams/SWIMLANE_KNW-MF-02.png)

---

## 3. Luồng chính (Main Flow / Basic Flow)

Luồng mô tả trường hợp chuẩn tác giả gửi duyệt công bố bài ở phạm vi `Department` hoặc `Company` và được `Editor / Approver` chấp thuận:

1. **[Author]** Hoàn thiện nội dung bản nháp (`erp.knowledge.article.version` trạng thái `draft`), kiểm tra danh sách nguồn tham khảo (`erp.knowledge.reference`) và chọn phạm vi chia sẻ dự kiến (`proposed_scope`) là `Department` hoặc `Company`.
2. **[Author]** Thực hiện thao tác **Gửi duyệt** (`submit` action).
3. **[Odoo Knowledge System]** Kiểm tra đồng bộ phía máy chủ (server-side):
   - Quyền gửi duyệt của tác giả (`Author` + chủ sở hữu/người chịu trách nhiệm hợp lệ).
   - Trạng thái bản nháp và thông tin tối thiểu bắt buộc (tiêu đề, chủ đề, nội dung đã sanitize HTML/Markdown).
   - Phạm vi chia sẻ (`Department` / `Company`) và ngữ cảnh công ty (`company_id`).
   - Điều kiện nguồn tham khảo bắt buộc theo chính sách bài viết.
4. **[Odoo Knowledge System]** Tạo bản chụp nội dung bất biến tại thời điểm gửi (*draft snapshot*, lưu `submitted_snapshot` và `snapshot_hash`), chuyển phiên bản đề xuất sang `pending_review` (ghi `submitted_by`, `submitted_at`), tạo bản ghi `erp.knowledge.review.request` (trạng thái `pending`, gắn `article_id`, `version_id`, `submitter_id`, `submitted_scope`, `proposed_scope`, `submitted_at`, `company_id`) và ghi `erp.knowledge.audit.log` (`operation = submit`).
5. **[Odoo Knowledge System]** Đưa yêu cầu vào hàng đợi duyệt chung cho các `Editor / Approver` có thẩm quyền đúng `company_id` và `department` tương ứng; **chỉ hiển thị metadata tối thiểu phục vụ nhận việc và ẩn hoàn toàn nội dung bản nháp/snapshot trước khi có người nhận duyệt (`claim`)** cũng như đối với người không đủ thẩm quyền.
6. **[Editor / Approver]** Xem danh sách metadata yêu cầu đang chờ trong hàng đợi thuộc phạm vi thẩm quyền và chủ động nhấn **Nhận duyệt** (`claim` action).
7. **[Odoo Knowledge System]** Kiểm tra phía máy chủ: thẩm quyền của Editor/Approver theo công ty/phòng ban, quy tắc **chống tự duyệt** (`reviewer_id != submitter_id` và khác tác giả bài viết), đồng thời khóa nguyên tử (atomic lock) để đảm bảo tại một thời điểm chỉ **duy nhất 1 Editor/Approver** nhận thành công yêu cầu. Khi hợp lệ, gán `reviewer_id`, cấp quyền đọc riêng cho `submitted_snapshot` của yêu cầu này và ghi nhận thời điểm nhận duyệt.
8. **[Editor / Approver]** Mở bản chụp phiên bản trình duyệt (`submitted_snapshot`) và rà soát:
   - Tính đầy đủ, chính xác và phù hợp nghiệp vụ của nội dung.
   - Nguồn tham khảo và khả năng truy vết (quyền truy cập nguồn được kiểm tra độc lập với quyền đọc bài).
   - Phạm vi chia sẻ dự kiến (`Department` / `Company`).
   - Tính hợp lệ của phiên bản được gửi.
9. **[Editor / Approver]** Xác nhận bài đáp ứng đầy đủ điều kiện và chọn **Chấp thuận công bố** (`decide` / `approve` action).
10. **[Editor / Approver]** Xác nhận **thời điểm công bố là ngay sau khi duyệt** *(phiên bản hiện tại không hỗ trợ đặt lịch công bố tự động trong tương lai)*.
11. **[Odoo Knowledge System]** Trước khi công bố, kiểm tra lại phía máy chủ trong cùng transaction:
    - Quyền hiệu lực hiện tại của `Editor / Approver` và tính hợp lệ của phạm vi/công ty.
    - Xác minh không tự duyệt (`decider != submitter/author`).
    - Đối chiếu `snapshot_hash` của bản chụp đã gửi với **revision đề xuất** để đảm bảo revision này chưa bị chỉnh sửa sau khi gửi duyệt *(không so nhầm với phiên bản `current` đã công bố trước đó)*.
12. **[Odoo Knowledge System]** Công bố đúng bản chụp đã được chấp thuận:
    - Chuyển phiên bản đề xuất sang `approved` → `current` (ghi `approved_by`, `reviewed_at`, `published_at`; nếu bài đã có phiên bản `current` trước đó thì chuyển bản cũ sang `historical`, không ghi đè).
    - Chuyển trạng thái bài viết `erp.knowledge.article` sang `published` với phạm vi đã duyệt và ghi nhận thời điểm công bố thực tế.
    - Cập nhật `erp.knowledge.review.request` sang `approved` kèm `reviewer_id`, `decided_at`.
    - Cập nhật chỉ mục tìm kiếm (`KNW-MF-03` / `KNW-MF-06`) theo đúng phạm vi quyền mới và ghi `erp.knowledge.audit.log` (`operation = approve`).

---

## 4. Luồng thay thế (Alternative Flows)

### A1 — Editor / Approver từ chối và trả về nháp *(Rẽ từ Bước 9 · SRS `TH-06`)*
1. **Điều kiện rẽ nhánh:** Bài chưa đạt chất lượng, sai phạm vi hoặc thiếu căn cứ cần bổ sung.
2. **Xử lý:**
   - **[Editor / Approver]** Chọn **Từ chối** (`decide` / `reject` action) và nhập bắt buộc lý do/góp ý (`decision_reason`).
   - **[Odoo Knowledge System]** Cập nhật `erp.knowledge.review.request` sang `rejected` (lưu `reviewer_id`, `decided_at`, `decision_reason`), chuyển revision đề xuất sang `rejected`, bảo toàn bản chụp `submitted_snapshot` để đối chiếu và ghi `erp.knowledge.audit.log` (`operation = reject`).
   - Nếu bài đã từng có phiên bản `current` công bố trước đó, bản `current` cũ **vẫn tiếp tục phục vụ bình thường** cho người đọc.
3. **Kết quả:** Tác giả nhận phản hồi và có thể tạo revision `draft` mới để chỉnh sửa rồi trình duyệt lại từ Bước 1.

### A2 — Bài ở phạm vi `Private` không qua hàng đợi duyệt *(Rẽ từ Bước 1 · SRS §6.2.3 & `TC-MF02-02`)*
1. **Điều kiện rẽ nhánh:** Tác giả chỉ sử dụng bài ở phạm vi `Private` (cá nhân chủ sở hữu).
2. **Xử lý:** **[Odoo Knowledge System]** Lưu và quản lý bài trong không gian cá nhân của chủ sở hữu; **không** tạo `erp.knowledge.review.request` và **không** đưa vào hàng đợi duyệt chung.
3. **Kết quả:** Kết thúc luồng; chỉ khi tác giả muốn mở rộng chia sẻ sang `Department` hoặc `Company` mới kích hoạt gửi duyệt từ Bước 2. *(Trong thời gian chờ duyệt, quyền thực tế chưa được mở rộng.)*

### A3 — Manager điều phối lại người duyệt phụ trách *(Rẽ từ Bước 7–8 · SRS `TH-09`)*
1. **Điều kiện rẽ nhánh:** Editor/Approver đã nhận duyệt nhưng không thể tiếp tục xử lý, cần chuyển giao trong phạm vi quản lý.
2. **Xử lý:**
   - **[Manager]** Gọi hành động điều phối (`reassign`) chỉ định `Editor / Approver` khác đủ thẩm quyền (và khác tác giả bài viết) kèm lý do điều phối.
   - **[Odoo Knowledge System]** Cập nhật `reviewer_id` mới, thu hồi quyền xem `submitted_snapshot` của người cũ, cấp cho người mới và ghi nhận đầy đủ người điều phối, thời điểm, lý do vào `erp.knowledge.audit.log`.
   - Việc điều phối **không** làm thay đổi `submitted_snapshot` hay nội dung phiên bản, và **không** mặc nhiên cấp quyền đọc bài `Private` hay nội dung cho `Manager`.
3. **Kết quả:** Quay lại Bước 8 với `Editor / Approver` mới tiếp nhận rà soát.

### A4 — Tác giả đề nghị thu hẹp phạm vi bài đã công bố *(Rẽ từ Bước 1 · SRS §6.2.3 & `TH-10`)*
1. **Điều kiện rẽ nhánh:** Bài đã ở trạng thái `published`, tác giả đề nghị thu hẹp phạm vi (`Company → Department/Private` hoặc `Department → Private`).
2. **Xử lý:**
   - **[Author]** Gửi đề nghị nêu rõ phạm vi hiện hành (`submitted_scope`), phạm vi đề xuất (`proposed_scope`) và lý do; chủ sở hữu **không được tự áp dụng** thay đổi phạm vi đã công bố.
   - Trong thời gian chờ duyệt, quyền cũ vẫn giữ nguyên.
   - **[Editor / Approver]** Xem xét và quyết định chấp thuận hoặc từ chối.
   - Nếu chấp thuận: **[Odoo Knowledge System]** áp dụng phạm vi mới ngay lập tức, cập nhật chỉ mục tìm kiếm/cache để đường dẫn cũ không vượt quyền mới, lưu truy vết quyết định và giữ nguyên lịch sử phiên bản cũ. Nếu từ chối: giữ nguyên phạm vi hiện hành.
3. **Kết quả:** Kết thúc luồng với trạng thái phạm vi được xác nhận và truy vết đầy đủ.

---

## 5. Luồng ngoại lệ & Ca lỗi bắt buộc (Exception Flows)

### E1 — Thiếu thông tin tối thiểu hoặc thiếu nguồn tham khảo bắt buộc *(Rẽ từ Bước 3 hoặc Bước 8 · SRS `TH-01`, `TH-02`)*
1. **Tình huống lỗi:** Bài thiếu trường tối thiểu (tiêu đề, chủ đề, nội dung hợp lệ) hoặc thiếu nguồn tham khảo bắt buộc để xác minh quy định/khẳng định trọng yếu.
2. **Xử lý hệ thống:**
   - Tại Bước 3: Chặn gửi duyệt, giữ bài ở trạng thái `draft` và thông báo cụ thể thông tin/nguồn cần bổ sung.
   - Tại Bước 8: `Editor / Approver` **không được phép** miễn yêu cầu truy vết hoặc công bố bài thiếu căn cứ; bắt buộc trả về nháp kèm yêu cầu bổ sung nguồn.
3. **Kết quả:** Bản nháp vẫn được lưu an toàn để tác giả bổ sung và trình lại.

### E2 — Không có Editor / Approver đủ thẩm quyền *(Rẽ từ Bước 5 · SRS `TH-03`)*
1. **Tình huống lỗi:** Tại thời điểm gửi duyệt chưa có `Editor / Approver` nào phụ trách công ty/phòng ban tương ứng.
2. **Xử lý hệ thống:** Giữ yêu cầu ở trạng thái chờ phân công (`pending` trong hàng đợi), thông báo cho bộ phận quản trị; **tuyệt đối không** tự động mở rộng quyền hoặc đẩy bài sang người không đủ thẩm quyền.
3. **Kết quả:** Yêu cầu chờ cho đến khi có Editor hợp lệ hoặc được Manager điều phối hợp lệ.

### E3 — Hai Editor cùng nhận một yêu cầu duyệt đồng thời *(Rẽ từ Bước 7 · SRS `TH-04`)*
1. **Tình huống lỗi:** Nhiều `Editor / Approver` bấm **Nhận duyệt** trên cùng một `erp.knowledge.review.request` tại cùng thời điểm.
2. **Xử lý hệ thống:** Cơ chế khóa nguyên tử trong database transaction chỉ cho phép **duy nhất 1 thao tác thành công**; các yêu cầu đồng thời còn lại bị từ chối và nhận thông báo rõ ràng rằng bài đã có người phụ trách.
3. **Kết quả:** Không xảy ra tình trạng 2 người cùng duyệt hoặc ghi đè quyết định lẫn nhau.

### E4 — Tác giả cố gắng tự duyệt bài của chính mình *(Rẽ từ Bước 7 hoặc Bước 11 · SRS `TH-05`, `KNW-RQ-CORE-02`)*
1. **Tình huống lỗi:** Người thao tác nhận duyệt hoặc phê duyệt trùng với tác giả/người gửi bài *(bao gồm cả trường hợp người đó mang vai trò `Editor / Approver` hoặc `Manager` do kế thừa quyền `Author`)*.
2. **Xử lý hệ thống:** Từ chối ngay lập tức tại tầng server/ORM (cả trên UI lẫn lời gọi RPC trực tiếp), trả thông báo vi phạm tách bạch vai trò và ghi nhận sự kiện kiểm tra vào log nếu cần.
3. **Kết quả:** Yêu cầu duyệt giữ nguyên trạng thái trước đó, bài không được công bố.

### E5 — Xung đột phiên bản (`Version Conflict`) do bài bị sửa sau khi gửi *(Rẽ từ Bước 11 · SRS `TH-07`, `KNW-RQ-CORE-02`)*
1. **Tình huống lỗi:** Revision đề xuất đã bị thay đổi nội dung so với `submitted_snapshot` / `snapshot_hash` được chốt lúc gửi duyệt.
2. **Xử lý hệ thống:** Từ chối thao tác công bố, thông báo lỗi **xung đột phiên bản (`version conflict`)**, tuyệt đối không dùng quyết định duyệt của bản chụp cũ để công bố nội dung mới chưa qua rà soát.
3. **Kết quả:** Nội dung mới bắt buộc phải được tác giả đóng gói và trình duyệt lại thành một phiên bản mới từ Bước 1.

### E6 — Người duyệt không có quyền truy cập tài liệu/hồ sơ nguồn *(Rẽ từ Bước 8 hoặc Bước 11 · SRS `TH-08`)*
1. **Tình huống lỗi:** Bài có gắn liên kết tới tệp đính kèm hoặc hồ sơ nguồn riêng tư mà `Editor / Approver` không có quyền đọc độc lập.
2. **Xử lý hệ thống:** **Không** tự động mở rộng hay cấp quyền tải xuống/xem nguồn thông qua yêu cầu duyệt; hiển thị cảnh báo thiếu quyền xác minh nguồn.
3. **Kết quả:** Editor yêu cầu tác giả bổ sung căn cứ hợp lệ có thể kiểm tra (trả về nháp theo `A1`) hoặc chuyển xử lý theo đúng thẩm quyền.

---

## 6. Ràng buộc Dữ liệu, Trạng thái & Bảo mật (Đồng bộ `SWD.md`, `DATA_DICTIONARY.md`, `ROLE_MATRIX.md`)

### 6.1. Models & Chuyển đổi trạng thái bắt buộc

| Model (`erp_knowledge_student`) | Trạng thái trước | Trạng thái sau (Chấp thuận) | Trạng thái sau (Từ chối) | Ràng buộc cốt lõi |
| :--- | :--- | :--- | :--- | :--- |
| `erp.knowledge.article` | `draft` *(hoặc `published` nếu cập nhật)* | `published` | Giữ nguyên trạng thái cũ | Không xóa vật lý (`perm_unlink = 0`) |
| `erp.knowledge.article.version` | `draft` → `pending_review` | `approved` → `current` *(bản cũ → `historical`)* | `rejected` | Snapshot/Approved/Historical **bất biến**; lưu `submitted_by`, `submitted_at`, `reviewer_id`, `reviewed_at`, `review_reason`, `approved_by`, `published_at`, `snapshot_hash` |
| `erp.knowledge.review.request` | `pending` | `approved` | `rejected` | Chỉ qua action `submit`, `claim`, `decide` (`approve`/`reject`), `reassign`; lưu `submitted_snapshot`, `snapshot_hash`, `submitter_id`, `reviewer_id`, `submitted_at`, `decided_at`, `decision_reason` |
| `erp.knowledge.audit.log` | *(append-only)* | Ghi `submit`, `approve` | Ghi `submit`, `reject` | Chỉ ghi phía server, không cho role nghiệp vụ sửa/xóa |

### 6.2. Ràng buộc bảo mật bắt buộc khi hiện thực trên Odoo 19
1. **Không dùng `sudo()` để lách lỗi quyền:** Mọi hành động `submit`, `claim`, `decide` (`approve`/`reject`), `reassign` phải kiểm tra quyền người gọi, `company_id`, `department`, chủ sở hữu và phiên bản trên server.
2. **Không dùng ACL `write` thay cho action phê duyệt:** Không cho phép ghi trực tiếp `state = 'published'` hay tự sửa `reviewer_id` qua form/RPC.
3. **Cách ly tuyệt đối quyền xem `submitted_snapshot`:** Trước khi nhận duyệt (`claim`), hàng đợi chỉ hiển thị metadata tối thiểu và **không lộ nội dung draft/snapshot**; sau khi `claim`, chỉ `Editor / Approver` đang giữ `reviewer_id` hợp lệ được xem bản chụp; `Manager` không phụ trách chỉ xem metadata điều phối qua API lọc, không được đọc nội dung bài `Private`.
4. **Kiểm tra quyền nguồn độc lập:** Liên kết tới tệp đính kèm (`ir.attachment`) hoặc hồ sơ khác trong `erp.knowledge.reference` không bao giờ tự cấp quyền xem/tải cho người duyệt hoặc người đọc.

---

## 7. Tiêu chí chấp nhận & Ma trận Kiểm chứng (`KNW-AC-02`)

**Tiêu chí chấp nhận gốc (`KNW-AC-02`):**
> *Bản công bố đúng bản được duyệt và truy được người quyết định.*

**Bộ ca kiểm thử bắt buộc theo `KNW-RQ-CORE-02` (đồng bộ 100% với `docs/SRS.md` §6.2.9):**

| Mã kiểm thử | Tình huống kiểm chứng | Nhánh tương ứng | Kết quả mong đợi |
| :--- | :--- | :---: | :--- |
| `TC-MF02-01` | Tác giả gửi bài có phạm vi `Department` hoặc `Company` hợp lệ | Main Flow | Tạo bản chụp `submitted_snapshot` + `snapshot_hash`, đưa `review.request` vào hàng đợi đúng công ty/phòng ban |
| `TC-MF02-02` | Tác giả lưu bài có phạm vi `Private` | `A2` | Không đưa bài vào hàng đợi duyệt; chỉ chủ sở hữu truy cập được |
| `TC-MF02-03` | Editor ngoài phạm vi công ty/phòng ban xem yêu cầu duyệt | Main Flow (B5, B7) | Không hiển thị nội dung và không cho phép nhận duyệt |
| `TC-MF02-04` | Hai Editor đồng thời bấm nhận duyệt cùng một bài | `E3` (`TH-04`) | Duy nhất 1 người nhận thành công; người còn lại nhận thông báo bài đã có người phụ trách |
| `TC-MF02-05` | Tác giả cố gắng tự nhận duyệt hoặc tự duyệt bài mình tạo (kể cả role Manager) | `E4` (`TH-05`) | Hệ thống từ chối thao tác ở cả UI và RPC |
| `TC-MF02-06` | Người duyệt từ chối bài | `A1` (`TH-06`) | Revision đề xuất về `rejected`, lưu đầy đủ `decision_reason` và giữ bản chụp đối chiếu |
| `TC-MF02-07` | Bài thiếu thông tin tối thiểu hoặc thiếu nguồn bắt buộc | `E1` (`TH-01`, `TH-02`) | Không công bố; giữ bản nháp và yêu cầu bổ sung nguồn/thông tin |
| `TC-MF02-08` | Revision đề xuất bị sửa sau khi gửi duyệt | `E5` (`TH-07`) | Phát hiện `version conflict`, chặn công bố bản chưa được duyệt |
| `TC-MF02-09` | Editor đủ thẩm quyền chấp thuận bài hợp lệ | Main Flow (B9–B12) | Công bố ngay đúng bản chụp đã duyệt (`current`), lưu `reviewer_id`, `decided_at` và audit log |
| `TC-MF02-10` | Bài có liên kết đến nguồn/tệp riêng tư | `E6` (`TH-08`) | Không tự động mở rộng quyền truy cập nguồn cho người duyệt |
| `TC-MF02-11` | Manager điều phối lại người phụ trách duyệt | `A3` (`TH-09`) | Chuyển `reviewer_id`, ghi người điều phối/thời điểm/lý do vào audit log; không đổi bản chụp, không cấp quyền đọc cho Manager |
| `TC-MF02-12` | Tác giả đề nghị thu hẹp phạm vi bài `Company` → `Private` | `A4` (`TH-10`) | Giữ quyền cũ khi chờ duyệt; chỉ thu hẹp quyền & cập nhật chỉ mục sau khi Editor chấp thuận |
