# ROLE MATRIX — Ma trận phân quyền phân hệ Knowledge

**Đồ án Công nghệ phần mềm – Nhóm B | Odoo 19.0 Community**

| Thuộc tính | Nội dung |
| --- | --- |
| Phiên bản | 1.0 |
| Ngày lập | 18/12/2026 |
| Add-on | `erp_knowledge_student` |
| Phạm vi | Các model `erp.knowledge.*` và các điểm tích hợp liên quan |
| Đặc tả nghiệp vụ làm căn cứ | `SRS.md`, đặc biệt §2.5, §3, §4.5 và §6.1–6.7 |
| Căn cứ yêu cầu của giảng viên | `Odoo/Knowledge/REQUIREMENTS.md`, `Odoo/Knowledge/CUSTOMIZATION.md`, `Odoo/CUSTOMIZATION_GUIDE.md`, `Odoo/AI_REQUIREMENTS_STANDARD.md` |

Tài liệu quy định **quyền hiệu lực** của người dùng, các thao tác nghiệp vụ được phép và những ràng buộc mà Dev/QA phải áp dụng. Quy tắc được lựa chọn theo chính sách trong SRS của nhóm; không được coi tất cả chi tiết thiết kế của nhóm là câu chữ bắt buộc nguyên văn của giảng viên.

## 1. Vai trò và nguyên tắc phân quyền

### 1.1. Bốn nhóm quyền

| Nhóm quyền | Chức năng chính | Giới hạn bắt buộc |
| --- | --- | --- |
| `Reader` | Tìm, đọc bài đã công bố và phản hồi; sử dụng các chức năng AI trong phạm vi có quyền | Không được xem bản nháp/ghi chú biên tập, tự tạo hoặc công bố bài |
| `Author` | Các quyền Reader; tạo và chỉnh sửa bản nháp, tạo revision, gửi duyệt, đề nghị lưu trữ, quản lý nội dung được giao | Chỉ sửa nội dung có quyền; không tự duyệt/công bố bài mình tạo |
| `Editor/Approver` | Các quyền Author; tiếp nhận và quyết định duyệt, quản lý phân loại/liên kết trong thẩm quyền, quyết định lưu trữ bài chia sẻ | Không được tự duyệt; không tự động xem bài Private hoặc nguồn riêng tư của người khác |
| `Manager` | Các quyền Editor/Approver; quản lý danh mục/phạm vi được giao và điều phối người duyệt | Không được vượt giới hạn công ty, quyền nguồn, Private hay tự thay quyết định chuyên môn ngoài quyền được giao |

Các nhóm được khai báo theo thứ tự kế thừa `Reader` ← `Author` ← `Editor/Approver` ← `Manager` và đặt trong cùng `privilege_id` của Odoo 19.0. Người dùng `Portal`, `Public` và người không có nhóm Knowledge không có ACL trực tiếp trên `erp.knowledge.*`.

**Kế thừa quyền không phải miễn kiểm tra nghiệp vụ.** Ví dụ, một Editor hoặc Manager cũng có khả năng tạo bài do kế thừa Author nhưng **không được tự phê duyệt bài do chính mình tạo**.

### 1.2. Ý nghĩa của quyền

- **C – Create:** cho phép tạo bản ghi khi thỏa điều kiện nghiệp vụ.
- **R – Read:** cho phép đọc bản ghi/field được phép, không tự cấp quyền đến bản ghi liên kết.
- **U – Update/Write:** cho phép cập nhật những trường và trạng thái được phép, không đồng nghĩa được gọi thao tác duyệt/công bố.
- **D – Delete/Unlink:** xóa vật lý. **Không cấp quyền D tương tác cho bất kỳ vai trò nghiệp vụ nào** đối với dữ liệu có truy vết; lưu trữ/ngừng dùng theo quy trình thay vì xóa lịch sử.
- **`—`:** không có ACL trực tiếp. Nếu nghiệp vụ cần tác động, phải thông qua action/service có kiểm tra quyền cụ thể.

Ma trận CRUD ở §3 mô tả **quyền hiệu lực có điều kiện**, không phải file `ir.model.access.csv` đã sẵn sàng chép nguyên bảng. Khi sinh ACL, cần xem xét kế thừa nhóm và khả năng cộng dồn quyền trên Odoo; record rules, field restrictions và kiểm tra action phải tiếp tục hạn chế bản ghi và thao tác.

### 1.3. Điều kiện áp dụng trên mọi bản ghi

1. **Công ty:** Người dùng chỉ thao tác trong công ty được phép; khi dùng nhiều công ty phải tôn trọng cả công ty của hồ sơ và ngữ cảnh công ty hợp lệ. Không có quyền chéo công ty chỉ vì thuộc cùng role.
2. **Private:** Chỉ chủ sở hữu hiện hành được truy cập nội dung bài Private; không hỗ trợ mời người đọc riêng lẻ. Ngoại lệ hẹp: Editor/Approver **đang nhận duyệt và có thẩm quyền** được xem **snapshot gửi duyệt**, không phải toàn bộ bài Private hay các revision khác.
3. **Department:** Bài đã công bố chỉ được đọc nếu người dùng có quyền tương ứng tại **đúng công ty và phòng ban**. Người thuộc phòng ban khác không được tự động xem.
4. **Company:** Bài đã công bố chỉ được đọc trong đúng công ty và quyền tương ứng.
5. **Trạng thái:** Reader chỉ đọc nội dung hiện hành đã công bố. Bản nháp, phiên bản chờ duyệt và lịch sử không nằm trong tìm kiếm thông thường. Bài lưu trữ không là hướng dẫn hiện hành.
6. **Nguồn độc lập:** Quyền đọc bài không cấp quyền đọc file, case, message hoặc tài liệu liên kết. Mỗi nguồn phải được kiểm tra theo cơ chế quyền của **chính nguồn đó**.
7. **Đúng thời điểm:** Kiểm tra quyền/trạng thái lại khi mở URL, tải file, xuất dữ liệu, xử lý job, trả gợi ý AI, chấp nhận đề xuất hoặc chuyển trạng thái.
8. **Không tiết lộ:** Danh sách, số lượng kết quả, nhãn, tên tệp, đoạn trích, similarity score và lỗi không được để lộ metadata/nội dung ngoài quyền.
9. **Chống xung đột:** Các action xác nhận phải kiểm tra revision/snapshot hoặc source version; quyền bị thu hồi thì yêu cầu cũ không được tiếp tục dùng để vượt quyền.

## 2. Phạm vi đọc bài và phiên bản

| Đối tượng/trạng thái | Reader | Author | Editor/Approver | Manager |
| --- | --- | --- | --- | --- |
| Bài `Published` phạm vi Company | Đọc trong công ty được cấp | Như Reader | Như Reader | Như Reader |
| Bài `Published` phạm vi Department | Đọc trong công ty + phòng ban được cấp | Như Reader | Như Reader | Như Reader |
| Bài `Private` của chính mình | Không đọc bản nháp chỉ dựa trên Reader | Đọc/sửa theo quyền chủ sở hữu | Như Author nếu là chủ sở hữu | Như Author nếu là chủ sở hữu |
| Bài `Private` của người khác | Không | Không | **Không**; chỉ xem snapshot được phân công | **Không**; điều phối không cấp quyền đọc bài |
| Bản nháp/revision chưa duyệt của bài mình chịu trách nhiệm | Không | Đọc/sửa nếu được giao hợp lệ; riêng Private chỉ chủ sở hữu | Như Author | Như Author |
| Bản nháp/revision chưa duyệt của người khác | Không | Không | Chỉ snapshot yêu cầu đang được nhận duyệt trong phạm vi thẩm quyền | Tương tự Editor nếu được nhận duyệt hợp lệ; không chỉ vì là Manager |
| Phiên bản hiện hành đã công bố | Đọc nếu được phép đọc bài | Như Reader | Như Reader | Như Reader |
| Phiên bản lịch sử của bài Private | Không | Chủ sở hữu hiện hành | Chỉ nếu là chủ sở hữu | Chỉ nếu là chủ sở hữu |
| Phiên bản lịch sử của bài Department/Company | Không | Chủ sở hữu/người chịu trách nhiệm có quyền phù hợp | Có quyền xem lịch sử của bài chia sẻ trong phạm vi thẩm quyền | Như Editor trong phạm vi thẩm quyền |
| Bài `Archived` | Không xem như hướng dẫn hiện hành | Đọc lịch sử của bài mình quản lý theo quyền hiện tại | Đọc lịch sử bài chia sẻ trong phạm vi thẩm quyền | Như Editor; không tự xem được Private của người khác |

**Quyền xem lịch sử không hồi sinh quyền đã thu hồi.** Link gắn định danh version cũ vẫn giữ đích; hệ thống kiểm tra quyền hiện hành trước khi trả nội dung, đánh dấu bản lịch sử/đã lưu trữ, và từ chối hoặc chỉ hiển thị trạng thái không khả dụng khi không có quyền.

**Chú ý phân biệt quyền tác giả:** Người có vai trò `Author` không được đọc/sửa bản nháp của mọi tác giả. Phân quyền bản nháp dựa trên chủ sở hữu hoặc trách nhiệm được giao hợp lệ; không có quyền tập thể chỉ vì cùng nhóm `Author`.

## 3. Ma trận quyền CRUD hiệu lực trên từng model

Ký hiệu `R`, `CRU`, `RU` là những thao tác có thể được cấp **khi đồng thời đáp ứng §1–2 và §4**. `C/U` trên dữ liệu phát sinh từ quy trình chỉ được dùng thông qua action hợp lệ; không phải quyền tùy ý tạo/sửa trường nhạy cảm. Cột `System` là xử lý nội bộ theo service/worker có kiểm tra quyền, không phải một nhóm người dùng thứ năm.

| Model | Reader | Author | Editor/Approver | Manager | System / giới hạn trường hợp |
| --- | --- | --- | --- | --- | --- |
| `erp.knowledge.article` | R | CRU | CRU | CRU | Tạo/sửa bài của mình; sửa phạm vi, trạng thái công bố/lưu trữ chỉ qua action đã duyệt; không D |
| `erp.knowledge.article.version` | R | CRU | CRU | CRU | R của Reader chỉ phiên bản hiện hành đã công bố; U chỉ bản nháp mình quản lý; snapshot/approved/historical bất biến |
| `erp.knowledge.topic` | R | R | CRU | CRU | Chỉ danh mục chủ đề thuộc công ty/phạm vi được phép; ngừng dùng thay vì xóa |
| `erp.knowledge.tag` | R | R | CRU | CRU | Author được gắn tag đã có vào bài được phép sửa; Editor quản lý danh mục tag trong phạm vi được giao |
| `erp.knowledge.article.link` | R | CRU | CRU | CRU | R chỉ link có đích/metadata được phép; C/U link của bài mình quản lý, hoặc Editor quản trị liên kết bài chia sẻ thuộc thẩm quyền; không D vật lý |
| `erp.knowledge.reference` | R | CRU | CRU | CRU | R chỉ metadata nguồn được phép; C/U gắn với draft/revision hợp lệ; không mở quyền file/case đích |
| `erp.knowledge.review.request` | — | R | RU | RU | C qua action `submit`; Editor claim/approve/reject qua action; Manager reassign qua action, không đọc snapshot chỉ vì Manager |
| `erp.knowledge.archive.request` | — | R | RU | RU | C qua action `request_archive`; Editor approve/reject qua action; không D |
| `erp.knowledge.feedback` | CRU | CRU | CRU | CRU | C/R/U phản hồi của chính mình; Author của bài được xem phản hồi liên quan tới bài mình quản lý; không sửa của người khác |
| `erp.knowledge.source.case` | R | R | R | R | R **chỉ khi có quyền độc lập với case nguồn**; C phiên bản mới qua luồng nhập/adapter đã xác minh; người dùng không sửa/xóa case nguồn |
| `erp.knowledge.source.case.note` | R | R | R | R | R **chỉ khi được phép đọc case cha và ghi chú tương ứng**; chỉ nhập phiên bản/ghi chú qua nguồn được kiểm soát |
| `erp.knowledge.ai.run` | R | R | R | R | R chỉ job của chính người yêu cầu; C/trạng thái do service/worker hợp lệ; không trực tiếp sửa input snapshot |
| `erp.knowledge.ai.proposal` | R | R | R | R | R chỉ kết quả thuộc job của mình, còn hiệu lực và nguồn vẫn hợp lệ; quyết định qua action; không sửa output model |
| `erp.knowledge.ai.model` | — | — | — | — | Registry/checkpoint chỉ service triển khai quản lý; Manager xem **metadata an toàn** qua giao diện dịch vụ có kiểm tra quyền |
| `erp.knowledge.audit.log` | — | — | — | — | Chỉ hệ thống ghi audit; Manager xem **báo cáo được lọc và ẩn dữ liệu nhạy cảm**, không có quyền đọc thẳng log gốc |

### 3.1. Giới hạn việc chuyển ma trận thành ACL Odoo

1. **Không triển khai “D = không” chỉ bằng cách ẩn nút Delete.** Không cấp `perm_unlink` cho các nhóm nghiệp vụ và kiểm soát cả lời gọi `unlink` từ RPC/service; xử lý mất hiệu lực qua trạng thái.
2. **Không dùng ACL để biểu đạt quyền phê duyệt.** ACL `write` nếu cần cho Editor/Manager phải đi kèm kiểm tra hành động, field được sửa, người tạo, người đang phụ trách và phiên bản; không được viết trực tiếp `state = published/archived` hoặc `reviewer_id` theo ý người gọi.
3. **Không cấp Manager quyền đọc rộng trên `review.request` rồi chỉ ẩn snapshot ở giao diện.** Manager không phụ trách chỉ xem metadata tối thiểu phục vụ điều phối qua API riêng; không được trả snapshot/nội dung khi đọc record tùy ý.
4. **Không dùng các ACL kế thừa để làm mất quyền Private.** Các record rules theo nhóm trong Odoo có thể mở rộng nhau (OR), trong khi global rules áp dụng đồng thời (AND). Điều kiện công ty và cấm truy cập Private của người khác phải tồn tại ở lớp bất biến áp dụng cho tất cả nhóm và các đường vào dữ liệu. Quyền xem snapshot chỉ được cấp qua đường truy cập yêu cầu duyệt riêng, không mở bản ghi article/version Private.
5. **Không cho Reader đọc lịch sử chỉ vì Reader có ACL `read` trên `article.version`.** Điều kiện R theo record và phạm vi phải chặn các bản nháp, bản lịch sử, bản bị thu hồi.
6. **Không tạo cổng import case cho Manager bằng quyền `write` rộng trên `source.case`.** Nếu cho phép nhập thủ công, action nhập có kiểm tra nguồn/quyền/trùng và tạo phiên bản có truy vết; không sửa hồ sơ gốc tùy ý.
7. **`—` trên model không cấm một action được xác định rõ.** Action có thể dùng quyền thực thi nội bộ có giới hạn sau khi kiểm tra user/company/record/version và các trường được trả về; không `sudo()` tùy tiện hoặc trả nguyên recordset nhạy cảm.

### 3.2. Tác vụ hệ thống và worker

- Worker AI nhận **ngữ cảnh người yêu cầu** và ID công ty, luôn kiểm tra lại quyền với article, version, case và source span trước suy luận, trước xuất kết quả và trước chấp nhận.
- Job không được tự công bố, sửa nội dung, điều chỉnh quyền chia sẻ hay xóa lịch sử. Nếu thay đổi nguồn hoặc mất quyền, đề xuất được loại hoặc chuyển `expired`.
- Service tạo snapshot, chuyển trạng thái, ghi audit, cập nhật chỉ mục, đồng bộ case qua adapter. Các thao tác phải chạy trong transaction và thực thi idempotently.
- Tài khoản kỹ thuật, cấu hình mạng, checkpoint và artifact huấn luyện không trở thành quyền trực tiếp của mọi người có role Manager; chúng tuân thủ phân quyền vận hành riêng và không được lộ token/secret.

## 4. Ma trận quyền thao tác nghiệp vụ

Ký hiệu: **✓** được phép theo điều kiện; **O** chỉ tác giả/chủ sở hữu hoặc người được giao hợp lệ; **A** chỉ khi đủ thẩm quyền và/hoặc là người nhận duyệt hợp lệ; **–** không được phép. Manager kế thừa Editor/Author nhưng không được miễn điều kiện O/A hoặc tự duyệt.

| Thao tác | Reader | Author | Editor/Approver | Manager | Điều kiện bắt buộc / SRS |
| --- | --- | --- | --- | --- | --- |
| Tìm/đọc bài hiện hành | ✓ | ✓ | ✓ | ✓ | Published, đúng Company/Department, ACL trước search (§6.3) |
| Tạo và lưu bài nháp | – | O | O | O | Chủ đề có quyền; kiểm tra công ty, owner, rich text (§6.1) |
| Xem/sửa bài Private của người khác | – | – | – | – | Không có chức năng chia sẻ Private trực tiếp (§2.5, §3.3) |
| Sửa nội dung bản nháp của mình | – | O | O | O | Không sửa snapshot đang duyệt hoặc phiên bản đã công bố (§6.1, §6.4) |
| Thay chủ đề/gắn tag, link bài | – | O | O/A | O/A | Không mở rộng quyền; thay nội dung đã công bố phải theo revision hợp lệ (§6.5) |
| Xem trước và kiểm tra nguồn | – | O | O/A | O/A | Chỉ xem nguồn riêng nếu có quyền nguồn độc lập (§6.1–6.2) |
| Gửi bài/revision để duyệt | – | O | O | O | Có bản nháp hợp lệ, snapshot cố định (§6.2) |
| Nhìn thấy hàng đợi duyệt | – | – | A | A | Chỉ metadata đủ nhận việc trong phạm vi; không lộ draft/snapshot trước khi nhận (§6.2) |
| Tự nhận yêu cầu duyệt | – | – | A | A | Không phải tác giả, đúng company/department, chưa có người nhận; chống nhận trùng (§6.2) |
| Đọc snapshot được nhận duyệt | – | – | A | A | Chỉ lượt duyệt đang phụ trách; không tự mở các bài/source Private khác (§6.2) |
| Duyệt/từ chối công bố | – | – | A | A | Không tự duyệt bài mình tạo; version bất biến, nguồn đủ, công bố ngay khi chấp thuận (§6.2) |
| Điều phối lại người duyệt | – | – | – | A | Chỉ Manager trong thẩm quyền; có lý do; không cần xem snapshot; người mới đủ quyền (§6.2) |
| Đề nghị mở rộng/thu hẹp phạm vi | – | O | O | O | Bản có chủ sở hữu/quyền thao tác; chưa làm đổi quyền khi chưa chấp thuận (§6.2) |
| Chấp thuận thay đổi phạm vi | – | – | A | A | Đúng thẩm quyền; không tác giả tự duyệt; cập nhật quyền/search và audit sau duyệt (§6.2) |
| Xem phiên bản lịch sử | – | O | A | A | Private chỉ owner; shared trong phạm vi; quyền hiện tại; không lộ nguồn (§6.4) |
| Khôi phục phiên bản cũ thành draft mới | – | O | O | O | Tạo revision mới; không khôi phục share cũ; nếu chia sẻ phải duyệt (§6.4) |
| Phản hồi Hữu ích/Không hữu ích | ✓ | ✓ | ✓ | ✓ | Mỗi user phản hồi của mình trên bài được phép đọc (§6.3) |
| Xem phản hồi bài mình quản lý | – | O | O | O | Chỉ bài mình phụ trách; không mở dữ liệu của bài khác (§6.3) |
| Quản trị danh mục topic/tag | – | – | A | A | Đúng công ty/phạm vi; ngừng dùng thay vì xóa (§6.5) |
| Đề nghị lưu trữ bài đã chia sẻ | – | O | O | O | Có lý do và bản thay thế nếu có; không tự archive ngay (§6.5) |
| Duyệt/từ chối lưu trữ bài chia sẻ | – | – | A | A | Không tự duyệt bài do mình tạo; kiểm tra version/ảnh hưởng link (§6.5) |
| Tự lưu trữ bài Private của mình | – | O | O | O | Chỉ owner, ghi lý do, không xóa lịch sử (§6.5) |
| Tìm tri thức bằng AI (MF-06) | ✓ | ✓ | ✓ | ✓ | Câu hỏi hợp lệ, nguồn Published/ACL/version đã lọc; không kết quả thì abstain |
| Chấp nhận/từ chối gợi ý tìm kiếm | ✓ | ✓ | ✓ | ✓ | Chỉ job của mình, còn quyền, feedback không đổi nguồn (§6.6) |
| Yêu cầu AI tạo bài từ case (MF-07) | ✓ | ✓ | ✓ | ✓ | Có quyền độc lập đối với case đã giải quyết; model AI đủ điều kiện hoạt động (§6.7) |
| Xem/từ chối đề xuất AI từ case | ✓ | ✓ | ✓ | ✓ | Chỉ đề xuất của mình và nguồn có quyền; không lộ PII hoặc source spans bị giới hạn (§6.7) |
| Chấp nhận AI proposal thành bản nháp | – | O | O | O | Có quyền tạo bài, nguồn/case còn hiệu lực, tạo nháp qua MF-01; không tự công bố (§6.7) |
| Nhập/sync hồ sơ nguồn có kiểm soát | – | – | – | A | Action kỹ thuật có kiểm tra provenance/quyền; tạo bản ghi phiên bản mới, không sửa ticket nguồn (§4.7) |
| Xem báo cáo audit/model metadata | – | – | – | A | Chỉ báo cáo lọc, không có quyền xem log gốc/snapshot, secret hoặc model artifacts |

**Chính sách khi Editor hoặc Manager là tác giả:** Role cao không được tự nhận hoặc tự quyết định trên bài, revision hay đề nghị lưu trữ do mình tạo. Để hoàn tất, cần một người duyệt khác đủ thẩm quyền. Trong trường hợp không có người duyệt hợp lệ, yêu cầu phải giữ chờ điều phối; không nới quyền để hoàn tất.

## 5. Record rules, field rules và bảo vệ nguồn

### 5.1. Record rules bắt buộc

Các điều kiện dưới đây là **yêu cầu logic**, không phải chuỗi domain Odoo có thể sao chép mà không xét quan hệ field thật:

| Nhóm dữ liệu | Điều kiện lọc bắt buộc |
| --- | --- |
| Article | `company_allowed` AND (`Private` → `owner = user`; `Department` → `department_allowed`; `Company` → `company_allowed`) AND (`Reader` → `Published`) trừ bản nháp thuộc trách nhiệm của Author |
| Version | Kế thừa mọi ràng buộc article; Reader chỉ `current_published_version`; Author chỉ draft thuộc trách nhiệm; Editor/Manager xem history shared trong thẩm quyền; không truy cập snapshot Private qua version gốc |
| Review request | Author chỉ yêu cầu của mình; Editor nhận việc theo phạm vi, chỉ reviewer đang phụ trách xem snapshot; Manager chỉ nhận metadata điều phối qua action lọc |
| Archive request | Author chỉ đề nghị của mình; Editor/Manager chỉ đề nghị shared thuộc thẩm quyền; bài Private không vào hàng đợi chung |
| Topic/tag | Không lộ danh mục/chủ đề bị giới hạn của công ty hoặc nhóm khác; không dùng số lượng bài để suy ra bài ngoài quyền |
| Article link / reference | Không lộ đích hoặc nguồn ngoài quyền; khi click, kiểm tra lại quyền bài/tệp/case đích |
| Feedback | User chỉ C/R/U phản hồi của mình; Author chỉ được xem feedback liên quan bài mình phụ trách |
| Source case/note | Chỉ người có quyền với case thật hoặc quyền sử dụng nguồn đã xác minh; note theo quyền case cha và phân loại riêng tư, không chỉ theo role Knowledge |
| AI run/proposal | Chỉ người tạo yêu cầu đọc kết quả của mình; trước khi trả dữ liệu còn kiểm tra quyền nguồn, version và trạng thái `expired`; worker đọc theo ngữ cảnh actor |
| Model registry/audit | Không cấp direct CRUD cho nhóm nghiệp vụ; action metadata/báo cáo phải lọc và che dữ liệu nhạy cảm |

**Thực thi Private:** Đặt điều kiện bảo mật không thể bị các group rules khác mở rộng (kết hợp ràng buộc global hoặc cơ chế kiểm tra ở lớp server/field có thử nghiệm chứng minh). Không được chỉ định một rule “Private = owner” cho Author rồi thêm một rule rộng “Manager = all” vì nhóm rule có thể hợp lại và làm lộ bài.

**Thực thi quyền xem lịch sử:** Quyền của `article.version` không chỉ dựa vào `state = historical`; cần ràng buộc đúng article, current owner/company/scope, đối tượng được phép xem lịch sử và xác nhận không khôi phục ACL của phiên bản cũ.

### 5.2. Các field và action không cho sửa trực tiếp

| Dữ liệu được bảo vệ | Quy tắc |
| --- | --- |
| `article.owner`, `company`, `department`, `scope`, `published_version`, `state` | Không để user cập nhật trực tiếp nhằm né review hoặc chuyển công ty; áp dụng action được kiểm soát, audit và kiểm tra phiên bản |
| `article.version` đã trình duyệt, approved, historical | Không sửa nội dung, source spans, checksum hay trạng thái bằng `write` tùy ý |
| `review.request` snapshot, người duyệt, quyết định, thời điểm | Chỉ action `submit`, `claim`, `decide`, `reassign` với điều kiện phân quyền và chống đồng thời |
| `archive.request` quyết định, người quyết định, trạng thái | Chỉ action đề nghị và quyết định lưu trữ; không tự duyệt |
| `source.case` mã nguồn/phiên bản, note, provenance | Chỉ luồng ingest có kiểm tra nguồn; không sửa tùy ý hay xóa ticket/case thật |
| `ai.run` input snapshot, actor, model/version, status | Chỉ worker/service có quyền; không sửa snapshot của người dùng sau khi tạo |
| `ai.proposal` output, citation, redaction, status | Chỉ worker phát hành; người dùng chỉ accept/reject qua action với kiểm tra ACL và source version |
| `ai.model` checkpoint/checksum/config; `audit.log` | Chỉ quy trình kỹ thuật được phép thao tác; audit append-only, checkpoint không gửi tới giao diện |

### 5.3. Tệp đính kèm, Discuss và nguồn ngoài

- `ir.attachment` **giữ ACL và record rules của Odoo/mô-đun nguồn**. Người đọc bài không được suy ra quyền tải file từ quyền đọc bài. Không tạo rule mới trên toàn bộ `ir.attachment` để phục vụ Knowledge.
- Với tệp liên kết hoặc ảnh nhúng, kiểm tra `res_model`/`res_id`, công ty, quan hệ bài/nguồn, token hợp lệ và quyền bản ghi nguồn. URL hoặc `access_token` không thay thế quyền nội bộ.
- `mail.message`/Discuss chỉ tham chiếu Knowledge bằng liên kết. Đọc message không cấp quyền article; đọc article không cấp quyền message hoặc attachment gốc. Không thêm ACL rộng lên `mail.message`.
- Tích hợp Helpdesk chưa xác minh (`pending`): không mặc định model ticket native tồn tại. Nếu case đã nhập vào `erp.knowledge.source.case`, vẫn phải kiểm tra quyền đã ánh xạ từ nguồn và phạm vi sử dụng/công bố. Nếu không xác minh được thì không cấp quyền đọc hay tạo proposal từ case đó.
- Export, import, `search_read`, RPC, download và preview dùng chung logic kiểm tra quyền; không được xuất hàng loạt các cột nhạy cảm chỉ vì người dùng có ACL R trên model.

## 6. Kiểm thử phân quyền tối thiểu

Mỗi ca phải chạy bằng người dùng thật trong group tương ứng; có cả giao diện, URL trực tiếp, RPC và job nền. Không dùng `sudo()` để làm cho bài kiểm thử quyền thành công. Các ca sau **bổ sung**, không thay thế bộ kiểm thử MF và tối thiểu 30 ca tích hợp cho **mỗi** chức năng AI.

| Mã | Ca kiểm thử | Kết quả mong đợi |
| --- | --- | --- |
| `SEC-KNW-01` | User không thuộc group Knowledge gọi trực tiếp model `erp.knowledge.article` | Bị từ chối |
| `SEC-KNW-02` | Portal/Public mở bài qua URL hoặc RPC | Không nhận nội dung/metadata hạn chế |
| `SEC-KNW-03` | Reader tìm bài nháp của Author | Không trả tiêu đề, snippet, count hay nội dung |
| `SEC-KNW-04` | Reader đọc bài Company khác công ty | Bị từ chối |
| `SEC-KNW-05` | Reader thuộc phòng ban A mở bài Department B | Bị từ chối |
| `SEC-KNW-06` | Author B đọc bài Private của Author A | Bị từ chối |
| `SEC-KNW-07` | Editor/Manager đọc Private người khác khi chưa được nhận duyệt | Bị từ chối |
| `SEC-KNW-08` | Editor nhận duyệt bài từ Private chuyển sang Company | Chỉ được xem snapshot đúng yêu cầu, không xem bài Private/revision khác |
| `SEC-KNW-09` | Manager điều phối lại reviewer | Reviewer cũ mất quyền snapshot; reviewer mới có quyền sau khi được giao hợp lệ |
| `SEC-KNW-10` | Editor cũng là tác giả cố tự nhận/tự duyệt | Bị chặn cả qua button lẫn RPC |
| `SEC-KNW-11` | Hai Editor cùng claim một yêu cầu | Chỉ một lượt claim thành công |
| `SEC-KNW-12` | Reader cố `write` đổi `article.state` hoặc `scope` | Bị từ chối |
| `SEC-KNW-13` | Author cố trực tiếp cập nhật bài Published hoặc snapshot Pending | Bị chặn; phải tạo revision/đề nghị hợp lệ |
| `SEC-KNW-14` | Author yêu cầu Company → Private và thử sửa scope trước khi duyệt | Quyền vẫn giữ nguyên đến khi Editor chấp thuận; thao tác tắt kiểm duyệt bị chặn |
| `SEC-KNW-15` | Editor duyệt thu hẹp rồi Reader dùng kết quả search/cache cũ | Không truy cập được bài sau khi mất quyền |
| `SEC-KNW-16` | Editor quyết định trên revision đã bị sửa sau gửi duyệt | Không công bố revision chưa duyệt |
| `SEC-KNW-17` | Reader mở URL version lịch sử của bài shared | Bị từ chối; Author/Editor phù hợp được xem nếu còn quyền |
| `SEC-KNW-18` | Author phục hồi version cũ của bài từng Company nhưng nay Private | Tạo draft mới; không tự khôi phục quyền Company |
| `SEC-KNW-19` | Author cố tự duyệt lưu trữ bài shared | Bị từ chối |
| `SEC-KNW-20` | Chủ sở hữu lưu trữ bài Private | Thành công, có lý do/audit, không xóa lịch sử |
| `SEC-KNW-21` | Bài Archived còn trong vector index AI | Không được trả làm hướng dẫn hiện hành |
| `SEC-KNW-22` | Reader có quyền bài nhưng không có quyền `ir.attachment` nguồn | Đọc được bài, không tải được nguồn |
| `SEC-KNW-23` | Người dùng truy vấn tag/topic/related link ngoài quyền | Không rò tên, ID, số lượng, snippet hoặc link đích |
| `SEC-KNW-24` | Reader cập nhật feedback của người khác | Bị chặn; chỉ sửa feedback của mình |
| `SEC-KNW-25` | User Knowledge có role cao nhưng không có quyền case Helpdesk | Không đọc được case/note hoặc yêu cầu AI từ nguồn đó |
| `SEC-KNW-26` | Reader có quyền case, yêu cầu MF-07 rồi thử chấp nhận thành bài nháp | Được xem/từ chối đề xuất hợp lệ, không được tạo draft nếu thiếu Author |
| `SEC-KNW-27` | Worker chạy sau khi người yêu cầu mất quyền nguồn | Dừng hoặc hết hiệu lực, không trả nội dung bị thu hồi |
| `SEC-KNW-28` | User đọc trực tiếp `ai.run/proposal` của người khác | Bị từ chối, kể cả Manager không phải người yêu cầu |
| `SEC-KNW-29` | Manager truy vấn model registry/audit log gốc bằng RPC | Không có quyền direct CRUD; chỉ xem báo cáo lọc được phép |
| `SEC-KNW-30` | Một user có nhiều group, đổi company, mất group giữa tác vụ | Quyền hiệu lực không vượt phạm vi hiện tại; job không dùng quyền cũ |
| `SEC-KNW-31` | Thử export/import hàng loạt hoặc RPC `unlink` version/audit | Không xuất dữ liệu trái quyền; không xóa vật lý dữ liệu truy vết |
| `SEC-KNW-32` | Tệp đính kèm có URL/token cũ sau khi thu hồi quyền | Quyền nguồn hiện hành được kiểm tra; không dùng liên kết cũ để vượt quyền |

## 7. Hướng dẫn hiện thực và đối chiếu SRS

1. Tạo groups và implied groups theo Odoo 19.0; kiểm tra `privilege_id`, XML IDs và không kế thừa nhầm các nhóm quyền của module khác.
2. Tạo ACL tối thiểu trên tất cả **15 model**; những phần `C/U` chỉ phục vụ action phải được bảo vệ bởi `create/write/unlink` hoặc service layer để RPC thông thường không bypass được. Những model `—` chỉ được truy cập qua action an toàn khi thực sự cần.
3. Xây dựng global constraints cho giới hạn công ty và Private, kết hợp group rules cho Reader/Author/Editor/Manager; kiểm thử hiệu lực của **tổng hợp group rules**, không chỉ từng rule riêng lẻ.
4. Không dùng trường `groups` hoặc ẩn menu/nút làm cơ chế bảo mật duy nhất. Với snapshot, model field chứa bí mật, model registry, audit log và các bản ghi nguồn, phải bảo vệ ở server/field/action và dữ liệu trả về.
5. Khi user thay đổi công ty hoặc mất quyền, vô hiệu hóa kết quả search/AI/cache và kiểm tra lại tại thời điểm mở/accept/approve; không lưu quyền cũ như một token vĩnh viễn.
6. Gắn toàn bộ permission tests với `KNW-AC-01..07`, `SYS-02`, `LOCAL-01..03` và các test case trong SRS; kiểm tra bản cài, nâng cấp, rollback và quyền ordinary user theo `CUSTOMIZATION_GUIDE.md`.
7. Chỉ sử dụng dữ liệu demo và phương thức kiểm thử riêng để chạy test; không tuyên bố tích hợp Helpdesk hay quyền native Documents/Discuss đã đạt khi chưa xác minh trên bản cài thật.

**Nguyên tắc cuối:** Role chỉ xác định **ai có thể bắt đầu thao tác**; điều kiện bài, phạm vi, nguồn, phiên bản và trách nhiệm quyết định **thao tác có được thực hiện hay không**. Nếu một thao tác vi phạm bất kỳ điều kiện nào thì hệ thống phải từ chối, dù tài khoản là Editor hoặc Manager.
