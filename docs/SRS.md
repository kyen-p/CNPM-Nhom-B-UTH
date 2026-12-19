# Software Requirements Specification (SRS)

**Phân hệ Knowledge – Odoo 19.0**

**Đồ án môn Công nghệ phần mềm – Nhóm B**

| Thuộc tính | Nội dung |
| --- | --- |
| Phiên bản | 1.0 |
| Ngày lập | 18/12/2026 |
| Phạm vi | Phân hệ Knowledge trên Odoo 19.0 Community |
| Tài liệu phân quyền liên quan | `docs/ROLE_MATRIX.md` |

Tài liệu này đặc tả phương án nghiệp vụ và kỹ thuật của phân hệ Knowledge để thống nhất cách hiện thực và kiểm thử. Các quy tắc không được đặc tả nguồn quy định chi tiết được cụ thể hóa thành chính sách của phân hệ; yêu cầu bắt buộc vẫn truy vết qua mã FR/MF/RQ/AC.

---

## 1. Giới thiệu

### 1.1. Bối cảnh nghiệp vụ

Trong doanh nghiệp, tài liệu hướng dẫn, quy trình làm việc, quy định nội bộ và câu hỏi thường gặp có thể được lưu trữ phân tán tại nhiều nơi. Điều này gây khó khăn cho việc tìm kiếm, chia sẻ, xác minh nguồn gốc và xác định phiên bản tài liệu còn hiệu lực.

Phân hệ Knowledge được xây dựng nhằm tập trung và quản lý tri thức nội bộ theo một quy trình thống nhất, bao gồm biên soạn, kiểm duyệt, công bố, phân loại, quản lý phiên bản và lưu trữ. Việc truy cập, sử dụng và chia sẻ tri thức phải tuân thủ phạm vi quyền được cấp.

### 1.2. Mục tiêu hệ thống

Phân hệ Knowledge có các mục tiêu sau:

- Tổ chức và quản lý tập trung tri thức nội bộ.
- Hỗ trợ biên soạn bài tri thức có cấu trúc và nguồn tham khảo.
- Kiểm soát quy trình rà soát, phê duyệt và công bố bài viết.
- Hỗ trợ tìm kiếm, truy cập và sử dụng tri thức theo quyền.
- Quản lý lịch sử phiên bản, liên kết, phân loại và hiệu lực bài viết.
- Bảo đảm khả năng truy vết bài tri thức về nguồn liên quan.
- Hỗ trợ tìm kiếm tri thức theo câu hỏi bằng mô hình AI được huấn luyện hoặc fine-tune.
- Hỗ trợ tạo đề xuất bản nháp bài tri thức từ hồ sơ đã giải quyết bằng mô hình AI được huấn luyện hoặc fine-tune.

### 1.3. Mục đích tài liệu

Tài liệu này đặc tả phạm vi, yêu cầu chức năng, dữ liệu nghiệp vụ, quy tắc xử lý, yêu cầu phi chức năng và tiêu chí chấp nhận của phân hệ Knowledge.

Các yêu cầu được liên kết với mã định danh trong bộ đặc tả gốc nhằm bảo đảm khả năng truy vết khi thiết kế, phát triển, kiểm thử và nghiệm thu.

Tài liệu `ROLE_MATRIX.md` quy định chi tiết ma trận phân quyền và các biện pháp kiểm soát truy cập tương ứng.

### 1.4. Tài liệu tham chiếu

**Bộ đặc tả phân hệ Knowledge:**

- `Odoo/Knowledge/README.md`
- `Odoo/Knowledge/REQUIREMENTS.md`
- `Odoo/Knowledge/CUSTOMIZATION.md`
- `Odoo/Knowledge/EXAMPLES.md`

**Tài liệu kỹ thuật và yêu cầu chung:**

- `Odoo/CUSTOMIZATION_GUIDE.md`
- `Odoo/AI_REQUIREMENTS_STANDARD.md`
- `Odoo/REFERENCE_SOURCES.md`
- `Odoo/sources/platform_manifest.json`
- `.github/PULL_REQUEST_TEMPLATE.md`

Các mã được sử dụng trong tài liệu:

| Tiền tố | Ý nghĩa |
| --- | --- |
| `KNW-FR` | Yêu cầu chức năng |
| `KNW-MF` | Luồng nghiệp vụ |
| `KNW-RQ-CORE` | Hợp đồng yêu cầu nghiệp vụ nền |
| `KNW-AI` | Yêu cầu đối với chức năng AI (`KNW-AI-01-RQ-01..10`, `KNW-AI-02-RQ-01..10`) |
| `KNW-AC` | Tiêu chí chấp nhận |
| `TC-MFxx-yy` | Trường hợp kiểm thử của luồng `KNW-MFxx` |
| `DATA`, `EXP`, `SYS`, `LOCAL` | Yêu cầu chung của chuẩn AI: dữ liệu, thực nghiệm, tích hợp vận hành, chạy nội bộ |
| `G0`–`G4` | Các cổng kiểm soát của chuẩn AI (bài toán, dữ liệu, model, tích hợp, nghiệm thu) |

---

## 2. Phạm vi và nền tảng triển khai

### 2.1. Nền tảng kỹ thuật

| Thành phần | Đặc tả |
| --- | --- |
| Hệ thống ERP | Odoo 19.0 Community |
| Cơ sở dữ liệu | PostgreSQL 15 |
| Add-on | `erp_knowledge_student` |
| Thư mục add-on | `custom_addons/erp_knowledge_student` |
| Public dependencies đã đối chiếu | `base`, `mail` |
| Phương án triển khai | Xây dựng phân hệ Knowledge bằng add-on tùy chỉnh |

### 2.2. Phương án triển khai Knowledge

Ứng dụng `knowledge` không có trong kho mã nguồn Odoo 19.0 Community công khai đã được đối chiếu trong bộ tài liệu nền tảng.

Phân hệ Knowledge được triển khai bằng add-on `erp_knowledge_student` trên Odoo Community, sử dụng các dịch vụ nền của Odoo và bổ sung các thành phần nghiệp vụ cần thiết.

Các đối tượng nghiệp vụ tùy chỉnh sử dụng namespace `erp.knowledge.*`. Model quản lý bài tri thức sử dụng tên `erp.knowledge.article`.

Việc hiện thực phải tuân thủ các nguyên tắc sau:

1. Sử dụng ORM, cơ chế người dùng và bảo mật của Odoo.
2. Không giả định model, field hoặc XML ID thuộc ứng dụng ngoài Community đã tồn tại.
3. Kiểm tra tính phù hợp của dependency và thành phần kế thừa theo đúng Odoo 19.0.
4. Thực hiện kiểm tra dữ liệu, quyền và trạng thái nghiệp vụ tại máy chủ.
5. Không thay thế quy trình nghiệp vụ bằng các thao tác CRUD đơn thuần.

### 2.3. Phạm vi chức năng

Phân hệ Knowledge bao gồm năm luồng nghiệp vụ nền và hai luồng nghiệp vụ AI.

| Mã | Chức năng |
| --- | --- |
| `KNW-MF-01` | Soạn bài tri thức có cấu trúc |
| `KNW-MF-02` | Rà soát và duyệt công bố bài |
| `KNW-MF-03` | Tìm và đọc tri thức nội bộ |
| `KNW-MF-04` | Cập nhật và đối chiếu phiên bản bài |
| `KNW-MF-05` | Liên kết, phân loại và lưu trữ tri thức |
| `KNW-MF-06` | Tìm tri thức theo câu hỏi có phiên bản và quyền |
| `KNW-MF-07` | Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết |

Hai luồng nghiệp vụ AI tương ứng với:

- `KNW-AI-01`: Tìm tri thức theo câu hỏi có phiên bản và quyền.
- `KNW-AI-02`: Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết.

Cả hai chức năng AI phải sử dụng mô hình do nhóm huấn luyện hoặc fine-tune, vận hành nội bộ và đáp ứng các yêu cầu về dữ liệu, checkpoint, baseline, ablation, đánh giá và kiểm soát nguồn. Không sử dụng API AI bên ngoài để thay thế phần mô hình bắt buộc.

### 2.4. Phạm vi tích hợp

Phân hệ có các điểm tích hợp nghiệp vụ với Documents, Helpdesk, Discuss và các thành phần AI.

Việc tích hợp phải bảo đảm kiểm soát quyền, nguồn dữ liệu, phiên bản và khả năng truy vết giữa các phân hệ.

Khả năng sử dụng ứng dụng hoặc model native phụ thuộc vào edition và môi trường Odoo thực tế. Tích hợp chưa được xác minh phải được phân biệt với tích hợp đã triển khai và kiểm thử thành công.

**Hợp đồng tích hợp**

Trạng thái tích hợp sử dụng hai giá trị: `adapter` (có điểm nối được xác định trong phương án thiết kế, vẫn phải kiểm thử thực tế) và `pending` (chưa xác minh đối tượng hoặc phụ thuộc vào phân hệ khác; không được tuyên bố hoàn thành end-to-end bằng dữ liệu giả lập).

| Phân hệ | Đối tượng dự kiến (theo `platform_manifest.json`) | Trạng thái | Hợp đồng dữ liệu với Knowledge |
| --- | --- | --- | --- |
| Documents | `ir.attachment`; app Documents nếu bản cài có; hoặc model mới do nhóm Documents xây | `adapter` với `ir.attachment`; `pending` với app Documents | Bài tham chiếu tệp theo mã tệp và thông tin nhận diện phiên bản/chấm kiểm nguồn nếu nguồn hỗ trợ. Quyền tệp được kiểm tra độc lập với quyền đọc bài. Không dùng `access_token` hoặc tệp công khai thay cho kiểm soát quyền nội bộ. |
| Helpdesk | Ứng dụng hoặc model hồ sơ đã giải quyết thực tế, chỉ sử dụng sau khi xác minh | `pending` | Knowledge không giả định Helpdesk có sẵn. Hồ sơ nguồn được đưa vào `erp.knowledge.source.case` (mục 4.7) qua adapter, lưu mã hồ sơ nguồn, sự kiện và phiên bản dữ liệu; chống xử lý trùng. |
| Discuss | `mail.message` và kênh trao đổi phù hợp sau khi xác minh môi trường cài đặt | `pending` đối với kênh trao đổi; `mail` là dependency có sẵn | Cho phép tham chiếu bài trong trao đổi bằng liên kết. Quyền đọc bài được kiểm tra tại thời điểm mở liên kết. Không tạo kênh chat song song làm mất quyền của message và tệp đính kèm gốc. |
| AI | Pipeline AI nội bộ của Knowledge (`erp.knowledge.ai.*`); nếu tích hợp model từ phân hệ AI phải kiểm tra hợp đồng riêng | Pipeline Knowledge: nội bộ; tích hợp AI dùng chung: `pending` | Knowledge chỉ cấp bài đã công bố, còn hiệu lực, theo quyền người yêu cầu, và cập nhật hoặc loại bỏ khi bài đổi hoặc bị lưu trữ. App AI thương mại không thay thế phần mô hình tự huấn luyện. |

Trao đổi giữa các phân hệ phải có mã hồ sơ nguồn, mã yêu cầu hoặc sự kiện và phiên bản dữ liệu. Bên nhận phải chống xử lý trùng. Kết quả chưa được hệ thống ngoài xác nhận không được tự động xem là thành công. Khi phân hệ phụ thuộc bị tắt hoặc lỗi, hệ thống hiển thị lý do và giữ hồ sơ ở trạng thái có thể đối soát.

### 2.5. Chính sách nghiệp vụ và thiết kế nền tảng

Các chính sách dưới đây được áp dụng thống nhất trong đặc tả chi tiết và ma trận quyền:

1. Phân hệ được tự xây bằng add-on `erp_knowledge_student` trên Odoo 19.0 Community và PostgreSQL 15, với `base`, `mail` là dependencies đã xác minh.
2. Bốn nhóm quyền là `Reader`, `Author`, `Editor/Approver`, `Manager`; mọi quyền chịu kiểm soát của công ty, chủ sở hữu, trạng thái và nguồn dữ liệu.
3. Phạm vi bài gồm `Private`, `Department`, `Company`. Bài Private chỉ chủ sở hữu được sử dụng; không có cơ chế mời người đọc riêng lẻ. Người duyệt chỉ được xem bản chụp trình duyệt khi bài được đề xuất chia sẻ.
4. Công bố trong phạm vi Department hoặc Company phải qua một lượt duyệt của Editor/Approver, không cho tác giả tự duyệt. Người duyệt tự nhận bài từ hàng đợi thuộc phạm vi quyền; Manager được điều phối lại người phụ trách.
5. Phê duyệt hợp lệ dẫn đến **công bố ngay** phiên bản đã duyệt. Không triển khai đặt lịch công bố trong phạm vi phiên bản này.
6. Mở rộng **hoặc thu hẹp** phạm vi bài đã công bố đều phải được Editor/Approver có thẩm quyền xác nhận trước khi quyền mới có hiệu lực. Tác giả chỉ được đề nghị thay đổi. Tất cả thay đổi quyền được lưu lịch sử.
7. Nội dung bài nhập và lưu bằng Markdown; hiển thị dưới HTML đã được làm sạch (mục 4.6). Phiên bản công bố và lịch sử không bị ghi đè; khôi phục tạo revision mới.
8. Bài được lưu trữ theo trạng thái, có lý do và bản thay thế nếu có. Đề nghị lưu trữ bài đã chia sẻ phải được duyệt; chủ sở hữu tự lưu trữ bài Private.
9. Tìm kiếm thường sử dụng từ khóa/chủ đề; tìm kiếm AI sử dụng Dual Encoder được fine-tune. AI tạo bài chỉ tạo đề xuất có nguồn và chuyển qua bước biên tập, không tự công bố.
10. Hai chức năng AI phải đáp ứng chuẩn dữ liệu, huấn luyện, đánh giá và chạy nội bộ theo `AI_REQUIREMENTS_STANDARD.md`; chưa có dữ liệu huấn luyện hoặc nguồn hồ sơ thật thì không được tuyên bố đã đạt nghiệm thu.

### 2.6. Các điều kiện phụ thuộc khi hiện thực

Danh mục chủ đề và người duyệt theo phòng ban/công ty được cấu hình theo dữ liệu tổ chức thực tế; không tự gán danh sách giả làm chính sách doanh nghiệp. Chưa áp dụng chu kỳ nhắc rà soát định kỳ hoặc tự xóa lịch sử lưu trữ khi chưa có căn cứ nghiệp vụ. Các điểm tích hợp Documents, Helpdesk, Discuss chưa xác minh giữ trạng thái `pending` theo mục 2.4.

Nguồn dữ liệu huấn luyện hợp lệ, cấu hình thiết bị và benchmark AI phải được xác nhận trước giai đoạn train theo các cổng G0–G4 của chuẩn AI. Những điều kiện này là **điều kiện nghiệm thu kỹ thuật**, không phải giả định đã hoàn thành.

---

## 3. Tác nhân và phân quyền

### 3.1. Tác nhân nghiệp vụ

| Tác nhân | Trách nhiệm |
| --- | --- |
| Tác giả | Biên soạn bài tri thức trong phạm vi được giao |
| Biên tập/Người duyệt | Rà soát nội dung và thực hiện công bố theo thẩm quyền |
| Người đọc | Tìm kiếm và sử dụng bài tri thức thuộc phạm vi được phép |

Các tác nhân trên thể hiện trách nhiệm trong quy trình nghiệp vụ. Quyền thao tác cụ thể được kiểm soát bằng nhóm quyền, ACL, record rules và các điều kiện nghiệp vụ tại máy chủ.

### 3.2. Nhóm quyền hệ thống

Phân hệ sử dụng bốn nhóm quyền nghiệp vụ:

| Nhóm quyền | Phạm vi trách nhiệm |
| --- | --- |
| `Reader` | Truy cập và sử dụng tri thức được phép |
| `Author` | Biên soạn và quản lý nội dung thuộc phạm vi được giao |
| `Editor/Approver` | Rà soát và xử lý công bố theo phạm vi thẩm quyền |
| `Manager` | Thực hiện các chức năng quản lý phân hệ trong phạm vi được cấp |

Các nhóm được thiết kế theo cơ chế phân cấp quyền phù hợp với Odoo 19.0: bốn nhóm được khai báo dưới cùng một `privilege_id` và kế thừa theo thứ tự `Reader` ← `Author` ← `Editor/Approver` ← `Manager`. Trong Odoo 19.0, `res.groups` dùng `privilege_id`, không gắn `category_id` trực tiếp theo cách của các phiên bản cũ (`CUSTOMIZATION_GUIDE.md` mục 4).

Người dùng Portal và Public không thuộc nhóm nào của phân hệ và không có quyền truy cập bất kỳ model `erp.knowledge.*` nào.

Việc thuộc nhóm có cấp quyền cao hơn không mặc nhiên loại bỏ các giới hạn về công ty, chủ sở hữu, trạng thái bài hoặc quyền truy cập nguồn.

Ma trận quyền CRUD cho từng model, quyền trên từng bản ghi và các điều kiện bảo vệ nghiệp vụ được quy định trong `ROLE_MATRIX.md`.

### 3.3. Phạm vi truy cập bài tri thức

Bài tri thức được quản lý theo các phạm vi truy cập:

| Phạm vi | Nguyên tắc truy cập |
| --- | --- |
| Cá nhân (`Private`) | Chỉ chủ sở hữu được truy cập trong phạm vi cá nhân; không cấp quyền đọc riêng lẻ cho người khác |
| Đơn vị (`Department`) | Chỉ người dùng thuộc đơn vị được cấp quyền mới có thể truy cập |
| Công ty (`Company`) | Người dùng thuộc công ty được cấp quyền có thể truy cập theo vai trò và trạng thái bài |

Phạm vi truy cập không thay thế điều kiện về trạng thái công bố. Người dùng chỉ có quyền `Reader` không được truy cập bản nháp dù thuộc cùng đơn vị hoặc công ty.

Khi chủ sở hữu dự định chuyển bài Private sang Department hoặc Company để chia sẻ, Editor/Approver được xem **bản chụp gửi duyệt** theo nhiệm vụ được giao; thao tác này không cấp quyền xem toàn bộ các bản nháp Private khác hoặc nguồn liên kết.

Trong môi trường nhiều công ty, mọi thao tác phải tuân thủ công ty và phạm vi dữ liệu được cấp quyền. Quyền ở một công ty không tự động có hiệu lực đối với dữ liệu của công ty khác.

### 3.4. Nguyên tắc kiểm soát truy cập

Hệ thống phải kiểm tra quyền tại máy chủ đối với mọi thao tác truy cập hoặc thay đổi dữ liệu.

Cơ chế kiểm soát quyền bao gồm:

- Truy cập bài qua giao diện hoặc URL trực tiếp.
- Tìm kiếm và truy xuất nội dung.
- Tạo, sửa, xóa và chuyển trạng thái bản ghi.
- Tải tệp đính kèm và xuất dữ liệu.
- Gọi phương thức RPC.
- Xử lý tác vụ nền và truy xuất dữ liệu phục vụ AI.

Bài nháp và ghi chú biên tập không được hiển thị cho người dùng chỉ có quyền đọc bài đã công bố.

Liên kết tới bài viết, tệp hoặc hồ sơ nguồn không được tự động mở rộng quyền truy cập đối tượng được liên kết.

Các thao tác đặc quyền không được sử dụng để bỏ qua kiểm tra quyền nghiệp vụ hoặc giới hạn công ty.

### 3.5. Tạm ngưng chức năng

Khi một chức năng tùy chỉnh bị tạm ngưng theo cấu hình hoặc quyền, hệ thống phải ngăn các thao tác mới không được phép.

Việc tạm ngưng chức năng không được thực hiện bằng cách gỡ cài đặt add-on để ẩn chức năng.

Các tác vụ đang xử lý phải duy trì trạng thái để có thể theo dõi và truy vết.

---

## 4. Dữ liệu và vòng đời nghiệp vụ

### 4.1. Các đối tượng dữ liệu chính

| Đối tượng | Thông tin nghiệp vụ | Vòng đời |
| --- | --- | --- |
| Bài tri thức | Tiêu đề, nội dung, chủ đề, tác giả, nguồn tham khảo | Nháp → Có phiên bản công bố → Lưu trữ; có thể đồng thời có bản sửa chờ duyệt |
| Phiên bản bài | Nội dung chụp, người chỉnh sửa, lý do, hiệu lực | Nháp → Chờ duyệt → Được duyệt/Từ chối → Hiện hành/Lịch sử |
| Chủ đề/Liên kết | Phân loại, từ khóa, quan hệ bài, quyền | Đang dùng → Ngừng dùng |

Các đối tượng trên là thành phần dữ liệu nghiệp vụ. Tên trường, kiểu dữ liệu và quan hệ kỹ thuật phải được thể hiện nhất quán trong thiết kế model.

### 4.2. Vòng đời bài tri thức

Bài tri thức có trạng thái chính: `Draft`, `Published`, `Archived`; yêu cầu duyệt và từng phiên bản có trạng thái riêng (`Draft`, `Pending review`, `Approved`, `Current`, `Historical`, `Rejected`).

- **Nháp:** Bài chưa có phiên bản công bố; chỉ tác giả/chủ sở hữu và người được giao xử lý có quyền phù hợp truy cập.
- **Chờ duyệt:** Đây là **trạng thái của phiên bản đề xuất**, không buộc toàn bộ bài ngừng công bố. Khi V2 đang chờ duyệt, V1 đã công bố vẫn tiếp tục phục vụ người đọc có quyền.
- **Công bố:** Bài có phiên bản hiện hành được duyệt; danh sách tìm kiếm thông thường chỉ dùng phiên bản hiện hành và hợp lệ.
- **Lưu trữ:** Bài không còn làm hướng dẫn hiện hành; liên kết, quyền truy cập lịch sử và nguồn AI được xử lý theo mục 6.5.

Khi đề xuất bị từ chối, phiên bản đã gửi duyệt được giữ lại cùng lý do; tác giả có thể sửa một bản nháp mới. Phiên bản đang công bố không bị thay đổi bởi quyết định từ chối.

### 4.3. Quản lý phiên bản

Hệ thống phải lưu được lịch sử phiên bản, người chỉnh sửa, lý do thay đổi và thông tin hiệu lực.

Phiên bản đã gửi duyệt được quản lý bằng bản chụp nội dung (*snapshot*) để người duyệt kiểm tra đúng nội dung được trình.

Tác giả không được chỉnh sửa trực tiếp nội dung của phiên bản đang chờ duyệt. Việc thay đổi nội dung sau khi gửi phải được thực hiện trên bản nháp mới hoặc sau khi bài được trả về nháp theo quy trình.

Các thao tác chuyển trạng thái đã xác nhận phải kiểm tra phiên bản hồ sơ để phát hiện xung đột cập nhật đồng thời.

Việc công bố, đối chiếu và khôi phục phiên bản được đặc tả chi tiết trong `KNW-MF-02` và `KNW-MF-04`.

### 4.4. Nguyên tắc lưu trữ

Bài hết hiệu lực hoặc bị thay thế được xử lý bằng trạng thái lưu trữ thay vì mặc nhiên xóa toàn bộ lịch sử.

Việc lưu trữ phải ghi nhận người thực hiện, thời điểm và lý do. Bài thay thế được liên kết nếu có.

Bài lưu trữ không được sử dụng như hướng dẫn hiện hành trong kết quả tìm kiếm hoặc dữ liệu cấp cho AI.

Các liên kết tới bài đã lưu trữ hoặc bài không còn quyền truy cập phải được xử lý theo trạng thái và quyền hiện tại, không tự động trích dẫn nội dung cũ.

Phân hệ không tự động xóa bài đã lưu trữ hoặc lịch sử phiên bản. Chỉ triển khai quy trình xóa dữ liệu lưu trữ khi có chính sách lưu giữ cụ thể và bảo đảm ràng buộc truy vết.

### 4.5. Danh mục model nghiệp vụ `erp.knowledge.*`

Danh mục dưới đây là **phương án model nghiệp vụ của phân hệ** để Dev thiết kế và đối chiếu `ROLE_MATRIX.md`. Đây là các model tùy chỉnh, không phải model Odoo đã có sẵn; quan hệ và tên field cụ thể được xác định ở thiết kế dữ liệu mà không được làm mất các ràng buộc nghiệp vụ đã đặc tả.

| Model | Vai trò nghiệp vụ | Luồng liên quan |
| --- | --- | --- |
| `erp.knowledge.article` | Bài tri thức: tiêu đề, chủ đề, chủ sở hữu, người chịu trách nhiệm, phạm vi truy cập, công ty, phòng ban, trạng thái, bài cha (cấu trúc cây), phiên bản hiện hành | MF-01..05 |
| `erp.knowledge.article.version` | Phiên bản bài: nội dung chụp, người sửa, lý do thay đổi, hiệu lực (`Draft`, `Pending review`, `Approved`, `Current`, `Historical`, `Rejected`), liên kết phiên bản thay thế | MF-01, MF-02, MF-04 |
| `erp.knowledge.topic` | Chủ đề phân loại (Đang dùng, Ngừng dùng) | MF-01, MF-03, MF-05 |
| `erp.knowledge.tag` | Từ khóa gắn cho bài | MF-03, MF-05 |
| `erp.knowledge.article.link` | Liên kết giữa các bài: bài nguồn, bài đích, trạng thái hợp lệ | MF-05 |
| `erp.knowledge.reference` | Nguồn tham khảo của bài hoặc phiên bản: loại nguồn (tệp, bài, hồ sơ có mã, liên kết), mã nguồn, phiên bản nguồn và trạng thái hiệu lực | MF-01, MF-02 |
| `erp.knowledge.review.request` | Lượt duyệt công bố hoặc thay đổi phạm vi: bản chụp, người gửi, người nhận, quyết định, lý do, phạm vi trước/sau, thời điểm gửi, nhận, quyết định và công bố | MF-02, MF-04 |
| `erp.knowledge.archive.request` | Đề nghị lưu trữ: bài, phiên bản, lý do, bài thay thế (nếu có), quyết định, người quyết định | MF-05 |
| `erp.knowledge.feedback` | Phản hồi Hữu ích / Không hữu ích: người phản hồi, bài, phiên bản, kết quả, lý do | MF-03 |
| `erp.knowledge.source.case` | Hồ sơ nguồn đã giải quyết, đầu vào của `KNW-AI-02` (mục 4.7) | MF-07 |
| `erp.knowledge.source.case.note` | Ghi chú xử lý của hồ sơ nguồn; mỗi ghi chú là một đoạn nguồn để dẫn chứng | MF-07 |
| `erp.knowledge.ai.run` | Yêu cầu AI cho cả hai chức năng: loại tác vụ, người yêu cầu, bản chụp đầu vào, khóa chống trùng, phiên bản model, trạng thái vòng đời (`requested` đến `expired`) | MF-06, MF-07 |
| `erp.knowledge.ai.proposal` | Kết quả đề xuất của AI: Top-k bài/đoạn hoặc bài nháp đề xuất, nguồn, phiên bản, redaction report, quyết định của người dùng | MF-06, MF-07 |
| `erp.knowledge.ai.model` | Đăng ký phiên bản model: checkpoint, checksum, cấu hình, kết quả đánh giá | MF-06, MF-07 |
| `erp.knowledge.audit.log` | Nhật ký thao tác nhạy cảm: người thực hiện, thời điểm, trạng thái trước và sau, lý do | Toàn phân hệ (mục 7.4) |

### 4.6. Định dạng nội dung bài

**Định dạng lưu trữ.** Nội dung bài được nhập và lưu dưới dạng Markdown. Bản chụp phiên bản lưu đúng Markdown nguồn đã được gửi duyệt.

**Hiển thị.** Khi hiển thị, Markdown được chuyển thành HTML ở phía máy chủ rồi sanitize bằng danh sách phần tử cho phép. Việc sanitize không phụ thuộc vào trình duyệt hay giao diện.

**Phần tử được phép:** tiêu đề, đoạn văn, danh sách, bảng, khối mã, trích dẫn, nhấn mạnh, đường kẻ ngang, liên kết và hình ảnh từ tệp đính kèm nội bộ của hệ thống.

**Phần tử bị loại bỏ hoặc vô hiệu hóa:**

- Script, `iframe`, `object`, `embed`, `form` và thuộc tính xử lý sự kiện (ví dụ `onclick`).
- Liên kết có lược đồ nguy hiểm (ví dụ `javascript:`).
- HTML thô nhúng trong Markdown. HTML này được thoát ký tự (escape) và hiển thị như văn bản.
- Hình ảnh tải từ địa chỉ bên ngoài. Hình ảnh từ nguồn ngoài có thể làm rò rỉ nội dung ra ngoài (`LOCAL-02`).

**Kiểm thử.** Phải có trường hợp kiểm thử nội dung độc hại (script, thuộc tính sự kiện, liên kết nguy hiểm, ảnh từ xa) và xác nhận nội dung không được thực thi khi hiển thị bài, bản xem trước và bản chụp phiên bản.

### 4.7. Mô hình nguồn hồ sơ nội bộ `erp.knowledge.source.case`

**Mục đích.** Làm đầu vào chuẩn cho `KNW-AI-02`. Ứng dụng Helpdesk và các model ticket của Enterprise không được mặc định có trong Odoo 19.0 Community (`KNW-MF-07`, mục 6.7.9). Vì vậy Knowledge tự định nghĩa mô hình hồ sơ nguồn và nhận dữ liệu từ nguồn bên ngoài qua adapter, thay vì phụ thuộc trực tiếp vào model của phân hệ khác.

**Thông tin nghiệp vụ tối thiểu của một hồ sơ nguồn:**

| Thông tin | Yêu cầu |
| --- | --- |
| Hệ thống nguồn | Nơi hồ sơ xuất phát: nhập thủ công hoặc adapter từ Helpdesk (`pending`) |
| Mã hồ sơ nguồn | Định danh trong hệ thống nguồn |
| Phiên bản dữ liệu nguồn | Dùng cho kiểm tra thay đổi và chống xử lý trùng |
| Công ty và phòng ban | Dùng cho kiểm soát quyền |
| Người sở hữu hoặc người phụ trách hồ sơ | Dùng cho kiểm soát quyền |
| Trạng thái hồ sơ | Chỉ hồ sơ đã đóng mới đủ điều kiện làm đầu vào |
| Xác nhận kết quả xử lý | Có ghi nhận kết quả xử lý đã được xác nhận |
| Cho phép dùng làm nguồn công bố | Phản ánh quyền sử dụng và công bố nguồn liên quan |
| Cờ thông tin cá nhân | Đánh dấu hồ sơ hoặc ghi chú cần che dữ liệu |
| Thời điểm chốt dữ liệu (`cutoff`) | Dùng cho bản chụp đầu vào của AI |

**Ghi chú xử lý (`erp.knowledge.source.case.note`).** Mỗi ghi chú có nội dung, thứ tự, thời điểm, tác giả, loại (bước đã thử nhưng thất bại / bước được xác nhận / nguyên nhân / thông tin khách hàng) và đánh dấu dữ liệu cần che. Mỗi ghi chú là đơn vị đoạn nguồn (*source span*) mà bài đề xuất phải dẫn chiếu tới.

**Quy tắc:**

1. Hồ sơ chỉ đủ điều kiện làm đầu vào của `KNW-AI-02` khi đã đóng và có xác nhận kết quả xử lý (`TH-01` của `KNW-MF-07`).
2. Khóa nghiệp vụ gồm hệ thống nguồn, mã hồ sơ nguồn và phiên bản dữ liệu nguồn là duy nhất. Ràng buộc này được kiểm tra bằng ràng buộc cơ sở dữ liệu, không chỉ kiểm tra trước khi tạo.
3. Khi hồ sơ nguồn đổi phiên bản, các yêu cầu AI đã tạo từ phiên bản cũ phải chuyển sang `expired`.
4. Hồ sơ nguồn không được AI hoặc Knowledge tự sửa đổi.
5. Quyền đọc hồ sơ nguồn do model này kiểm soát độc lập. Việc người dùng có quyền tạo đề xuất bài không mở rộng quyền đọc hồ sơ.
6. Dữ liệu nhập qua adapter phải mang mã hồ sơ nguồn, mã yêu cầu hoặc sự kiện và phiên bản dữ liệu. Adapter chưa được xác minh với hệ thống nguồn thực có trạng thái `pending`. Không dùng dữ liệu giả lập để tuyên bố luồng end-to-end đã hoàn thành.

---

## 5. Yêu cầu chức năng

### 5.1. Danh mục yêu cầu

| Mã | Yêu cầu chức năng | Luồng nghiệp vụ |
| --- | --- | --- |
| `KNW-FR-01` | Hệ thống phải hỗ trợ soạn bài tri thức có cấu trúc và lưu bản nháp cùng nguồn liên quan. | `KNW-MF-01` |
| `KNW-FR-02` | Hệ thống phải hỗ trợ rà soát, duyệt và công bố bài với quyết định và phiên bản xác định. | `KNW-MF-02` |
| `KNW-FR-03` | Hệ thống phải hỗ trợ tìm và đọc tri thức nội bộ với ngữ cảnh nguồn và kiểm soát quyền. | `KNW-MF-03` |
| `KNW-FR-04` | Hệ thống phải hỗ trợ cập nhật, đối chiếu và lưu lịch sử phiên bản bài. | `KNW-MF-04` |
| `KNW-FR-05` | Hệ thống phải hỗ trợ liên kết, phân loại và lưu trữ tri thức theo trạng thái hiệu lực. | `KNW-MF-05` |
| `KNW-FR-06` | Hệ thống phải hỗ trợ tìm tri thức theo câu hỏi bằng mô hình tự huấn luyện, có nguồn, phiên bản và kiểm tra quyền. | `KNW-MF-06` |
| `KNW-FR-07` | Hệ thống phải hỗ trợ tạo đề xuất bài tri thức từ hồ sơ đã giải quyết bằng mô hình tự huấn luyện, có nguồn và kiểm tra quyền. | `KNW-MF-07` |

### 5.2. Quy tắc nghiệp vụ chung

1. Nội dung đã công bố phải xác định được người chịu trách nhiệm và phiên bản.
2. Bài nháp và ghi chú biên tập không được hiển thị cho người chỉ có quyền đọc bài đã công bố.
3. Liên kết tới bài viết hoặc tệp khác không tự động cấp quyền truy cập đối tượng được liên kết.

Các quy tắc trên được áp dụng xuyên suốt các chức năng có liên quan.

---

## 6. Đặc tả luồng nghiệp vụ

### 6.1. KNW-MF-01 — Soạn bài tri thức có cấu trúc

#### 6.1.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-01` |
| Yêu cầu chức năng | `KNW-FR-01` |
| Hợp đồng nghiệp vụ | `KNW-RQ-CORE-01` |
| Tiêu chí chấp nhận | `KNW-AC-01` |
| Tác nhân chính | Tác giả |
| Kích hoạt | Cần ghi nhận kiến thức mới |
| Tiền điều kiện | Người dùng có chủ đề và quyền đóng góp |

#### 6.1.2. Mô tả chức năng

Chức năng cho phép tác giả tạo và biên soạn bài tri thức dưới dạng bản nháp có cấu trúc.

Nội dung bài có thể bao gồm tiêu đề mục, danh sách, bảng, ví dụ và các liên kết tới nguồn tham khảo.

Bài nháp phải lưu thông tin người chịu trách nhiệm và được bảo vệ theo phạm vi quyền truy cập.

#### 6.1.3. Luồng chính

1. Tác giả chọn chủ đề và tạo bài nháp.
2. Tác giả nhập tiêu đề và biên soạn nội dung bằng các thành phần cấu trúc được hỗ trợ.
3. Tác giả gắn tệp hoặc nguồn tham khảo phù hợp với nội dung nếu đã có.
4. Tác giả xác định phạm vi truy cập của bài trong giới hạn được cấp quyền.
5. Tác giả xem trước bài viết và kiểm tra các liên kết.
6. Tác giả lưu bản nháp cùng thông tin người chịu trách nhiệm.

**Hậu điều kiện:** Bản nháp được lưu trong hệ thống với các thông tin nhận diện, nội dung đã nhập, người chịu trách nhiệm và nguồn tham khảo đã khai báo.

#### 6.1.4. Dữ liệu và ràng buộc

Theo `KNW-RQ-CORE-01`, hệ thống phải đáp ứng các yêu cầu sau:

| Thành phần | Yêu cầu |
| --- | --- |
| Cấu trúc bài | Hỗ trợ tổ chức bài theo cấu trúc cây |
| Nội dung | Quản lý tiêu đề, nội dung và trình soạn thảo |
| Nguồn tham khảo | Hỗ trợ liên kết nguồn và kiểm soát quyền nguồn |
| Phiên bản | Lưu và quản lý phiên bản nháp |
| Quan hệ cây | Không cho phép quan hệ vòng lặp |
| Nội dung định dạng | Xử lý an toàn nội dung rich text theo định dạng Markdown và danh sách phần tử cho phép tại mục 4.6 |
| Phân quyền | Không làm lộ bài nháp cho người chỉ có quyền đọc bài công bố |
| Bài nháp do AI đề xuất | Duy trì thông tin nguồn và các đoạn nguồn làm căn cứ |

Cơ chế kiểm tra quyền phải được thực hiện ở phía máy chủ. Việc ẩn bài hoặc nút thao tác trên giao diện không thay thế kiểm tra quyền truy cập.

#### 6.1.5. Quy tắc lưu bản nháp

**Thông tin bắt buộc khi lưu**

Một bản nháp phải có:

- Tiêu đề để nhận diện bài.
- Chủ đề hợp lệ thuộc phạm vi đóng góp được cấp.
- Tác giả được xác định từ tài khoản thực hiện.
- Người chịu trách nhiệm đối với nội dung bài.
- Thông tin công ty và phạm vi truy cập áp dụng.

Người chịu trách nhiệm mặc định là tác giả. Việc phân công cho người khác phải tuân thủ quyền và phạm vi dữ liệu được cấp.

Nội dung bài có thể chưa hoàn chỉnh tại thời điểm lưu nháp. Hệ thống cho phép lưu nháp khi chưa có nguồn tham khảo, nhưng phải đánh dấu cần bổ sung nếu bài chưa đáp ứng điều kiện nguồn bắt buộc.

**Quyền đối với bản nháp**

- Tác giả được xem và chỉnh sửa bản nháp do mình chịu trách nhiệm trong phạm vi được cấp.
- Người khác không được tự ý chỉnh sửa bản nháp chỉ vì cùng thuộc một nhóm quyền.
- Người duyệt được truy cập phiên bản trình duyệt được giao và trong phạm vi được cấp quyền.
- Người dùng chỉ có quyền `Reader` không được xem bản nháp qua giao diện, tìm kiếm, URL trực tiếp hoặc RPC.
- Việc liên kết nguồn không làm thay đổi quyền đối với tệp, bài hoặc hồ sơ nguồn.

#### 6.1.6. Quy tắc nguồn tham khảo

Nguồn tham khảo có thể được khai báo dưới dạng:

- Tệp hoặc tài liệu được quản lý trong hệ thống.
- Bài tri thức liên quan.
- Hồ sơ nghiệp vụ có mã định danh.
- Liên kết đến nguồn có thể nhận diện và kiểm tra.

Không bắt buộc mọi bài tri thức phải đính kèm tệp.

Mỗi nguồn cần có thông tin đủ để truy vết và được kiểm tra quyền độc lập với bài tri thức.

Việc tác giả khai báo một nguồn không đồng nghĩa nguồn đó đã được xác minh về tính chính xác hoặc hiệu lực.

Đối với bài do AI đề xuất, phải duy trì hồ sơ nguồn và từng đoạn nguồn làm căn cứ theo `KNW-AI-02`. Không được công bố nội dung AI khi không truy vết được các khẳng định thực tế tới nguồn phù hợp.

#### 6.1.7. Nhánh thay thế và ngoại lệ

**Trường hợp 1 — Thiếu nguồn bắt buộc**

Hệ thống cho phép tác giả lưu bản nháp và đánh dấu cần bổ sung nguồn. Việc gửi duyệt được kiểm tra theo quy tắc tại `KNW-MF-02`.

**Trường hợp 2 — Nguồn là tệp riêng tư**

Việc liên kết tệp riêng tư với bài tri thức không được làm thay đổi quyền truy cập của tệp hoặc biến tệp thành công khai.

**Trường hợp 3 — Quan hệ cây không hợp lệ**

Hệ thống phải ngăn các thao tác tạo quan hệ cha–con gây ra vòng lặp trong cấu trúc bài.

**Trường hợp 4 — Nội dung định dạng không an toàn**

Hệ thống phải xử lý an toàn các thành phần rich text không được phép, không để nội dung nguy hiểm được thực thi khi hiển thị bài.

**Trường hợp 5 — Không có quyền đóng góp vào chủ đề**

Hệ thống từ chối thao tác tạo hoặc chuyển bài vào chủ đề nằm ngoài phạm vi quyền của tác giả.

#### 6.1.8. Tiêu chí chấp nhận

**`KNW-AC-01`:** Người đọc thông thường không nhìn thấy bài nháp qua kết quả tìm kiếm hoặc URL trực tiếp.

Các điều kiện kiểm thử bổ sung:

1. Tác giả có quyền tạo và lưu được bản nháp với thông tin nhận diện bắt buộc.
2. Có thể lưu bản nháp chưa hoàn chỉnh hoặc chưa đủ nguồn tham khảo.
3. Bài thiếu nguồn bắt buộc được đánh dấu cần bổ sung.
4. Hệ thống ngăn quan hệ vòng lặp trong cây bài.
5. Nội dung định dạng không an toàn được xử lý phù hợp.
6. Liên kết nguồn không làm mở rộng quyền truy cập đối tượng liên quan.
7. Bài do AI đề xuất duy trì được thông tin nguồn và đoạn nguồn làm căn cứ.
8. Người không có quyền không truy cập được bản nháp bằng URL trực tiếp hoặc RPC.

---

### 6.2. KNW-MF-02 — Rà soát và duyệt công bố bài

#### 6.2.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-02` |
| Tên luồng | Rà soát và duyệt công bố bài |
| Yêu cầu chức năng | `KNW-FR-02` |
| Hợp đồng nghiệp vụ | `KNW-RQ-CORE-02` |
| Tiêu chí chấp nhận | `KNW-AC-02` |
| Tác nhân chính | Tác giả, Editor/Approver |
| Tác nhân hỗ trợ | Manager |
| Kích hoạt | Tác giả gửi bài để chia sẻ trong phạm vi phòng ban hoặc công ty |
| Tiền điều kiện | Bài đang ở trạng thái nháp, có đủ thông tin tối thiểu và tác giả có quyền thực hiện gửi duyệt |

#### 6.2.2. Mô tả nghiệp vụ

Chức năng cho phép tác giả gửi bài tri thức để người có thẩm quyền rà soát, quyết định công bố hoặc trả về nháp để chỉnh sửa.

Phân hệ áp dụng quy trình phê duyệt một cấp:

- Tác giả chịu trách nhiệm về nội dung và việc gửi bài.
- Editor/Approver chịu trách nhiệm rà soát và quyết định chấp thuận hoặc từ chối công bố.
- Tác giả không được tự phê duyệt bài do mình tạo.
- Mỗi lượt gửi duyệt chỉ có một Editor/Approver phụ trách tại một thời điểm.

Đối với việc phân công, hệ thống sử dụng hàng đợi chung. Editor/Approver có thẩm quyền tự nhận bài cần duyệt thay vì để tác giả tự lựa chọn người duyệt. Không triển khai thuật toán tự động phân phối công việc theo số lượng bài.

Manager được phép điều phối lại người phụ trách khi cần thiết trong phạm vi quản lý, nhưng không mặc nhiên có quyền xem nội dung bài riêng tư hoặc thay thế quyết định chuyên môn của người duyệt.

#### 6.2.3. Phạm vi áp dụng và chính sách công bố

Quy trình duyệt áp dụng đối với bài tri thức có mục đích chia sẻ trong phạm vi phòng ban hoặc công ty.

**Phạm vi Private**

- Bài Private chỉ thuộc quyền truy cập của chủ sở hữu theo quy tắc phân quyền.
- Bài Private không được đưa vào hàng đợi duyệt chung và không cần gửi duyệt để tiếp tục sử dụng trong phạm vi cá nhân.
- Khi có nhu cầu chia sẻ, tác giả phải lựa chọn phạm vi dự kiến là Department hoặc Company và gửi bài qua quy trình duyệt.
- Trong thời gian chờ duyệt, quyền truy cập thực tế chưa được mở rộng. Người duyệt chỉ được truy cập bản chụp phục vụ rà soát theo quyền được cấp.

**Phạm vi Department**

Bài sau khi được duyệt chỉ được truy cập bởi người dùng thuộc phòng ban tương ứng và có quyền phù hợp.

Editor/Approver chỉ được nhận và xử lý yêu cầu thuộc phòng ban và công ty nằm trong phạm vi thẩm quyền.

**Phạm vi Company**

Bài sau khi được duyệt có thể được truy cập bởi người dùng thuộc công ty tương ứng theo quyền được cấp.

Editor/Approver chỉ được nhận và xử lý yêu cầu thuộc công ty mà mình được cấp thẩm quyền.

**Kiểm soát thay đổi phạm vi**

- Việc mở rộng phạm vi chia sẻ từ Private sang Department hoặc Company phải thông qua quy trình duyệt.
- Việc mở rộng phạm vi từ Department sang Company cũng phải được duyệt trước khi có hiệu lực.
- Đối với bài đã công bố, tác giả có thể **đề nghị thu hẹp** phạm vi (Company → Department/Private hoặc Department → Private). Editor/Approver có thẩm quyền phải chấp thuận trước khi thay đổi có hiệu lực. Chủ sở hữu không được tự áp dụng thay đổi phạm vi đã công bố.
- Sau khi đề nghị được chấp thuận, hệ thống cập nhật ngay quyền truy cập, trạng thái tìm kiếm và lịch sử; các đường dẫn, chỉ mục hoặc cache cũ không được vượt qua quyền mới.

Trong môi trường nhiều công ty, quyền truy cập và công bố phải được kiểm tra theo công ty của bài. Quyền tại một công ty không mặc nhiên có hiệu lực đối với dữ liệu của công ty khác.

#### 6.2.4. Luồng nghiệp vụ chính

1. Tác giả hoàn thiện bài nháp và lựa chọn phạm vi chia sẻ dự kiến là Department hoặc Company.

2. Tác giả thực hiện thao tác gửi duyệt.

3. Hệ thống kiểm tra:
   - Quyền gửi duyệt của tác giả.
   - Trạng thái và thông tin tối thiểu của bài.
   - Phạm vi chia sẻ và công ty áp dụng.
   - Điều kiện nguồn tham khảo theo chính sách của bài.
   - Các yêu cầu bảo mật và dữ liệu liên quan.

4. Nếu hợp lệ, hệ thống tạo bản chụp phiên bản trình duyệt (*draft snapshot*) và ghi nhận yêu cầu duyệt, bao gồm:
   - Mã bài tri thức.
   - Phiên bản nội dung được gửi.
   - Tác giả và chủ sở hữu.
   - Phạm vi chia sẻ dự kiến.
   - Công ty và phòng ban áp dụng.
   - Danh sách nguồn tham khảo.
   - Thời điểm gửi duyệt.

5. Yêu cầu được đưa vào hàng đợi của những Editor/Approver có thẩm quyền tương ứng. Hệ thống không hiển thị nội dung bài cho người không đủ quyền.

6. Editor/Approver xem danh sách yêu cầu phù hợp và chủ động chọn chức năng nhận duyệt.

7. Hệ thống kiểm tra quyền và ghi nhận người nhận duyệt. Mỗi yêu cầu chỉ được một người nhận thành công tại một thời điểm.

8. Editor/Approver mở bản chụp phiên bản đã gửi và kiểm tra:
   - Tính đầy đủ, chính xác và phù hợp của nội dung.
   - Nguồn tham khảo và khả năng truy vết.
   - Phạm vi chia sẻ dự kiến.
   - Quyền truy cập bài và các tài liệu nguồn.
   - Tính hợp lệ của phiên bản được gửi.

9. Nếu bài đáp ứng các điều kiện, Editor/Approver chấp thuận công bố. Nếu không đáp ứng, Editor/Approver trả đề xuất về nháp kèm góp ý và lý do.

10. Người duyệt xác nhận **thời điểm công bố là ngay sau khi duyệt**. Hệ thống không đặt lịch công bố ở phiên bản này.

11. Trước khi công bố, hệ thống kiểm tra lại quyền người duyệt, điều kiện công bố và định danh phiên bản đã gửi.

12. Hệ thống công bố đúng bản chụp đã được chấp thuận, ghi nhận thời điểm thực tế và cập nhật chỉ mục tìm kiếm theo phạm vi quyền tương ứng.

**Hậu điều kiện:**

- Nếu được chấp thuận: Bài có trạng thái công bố, phiên bản được công bố xác định và thông tin người quyết định được lưu để truy vết.
- Nếu bị từ chối: Revision đề xuất được trả về quy trình biên tập kèm góp ý và lý do; bản đã công bố trước đó (nếu có) vẫn còn hiệu lực. Bản chụp đã gửi duyệt được lưu để đối chiếu.

#### 6.2.5. Kiểm tra nguồn tham khảo khi gửi duyệt

Bài viết có thể lưu nháp khi chưa đủ nguồn. Khi gửi duyệt, tác giả phải khai báo các nguồn cần thiết để kiểm tra những quy định, quy trình hoặc khẳng định dựa trên tài liệu ngoài bài. Không bắt buộc mọi bài có tệp đính kèm; nguồn có thể là hồ sơ nghiệp vụ, bài tri thức có nguồn, tài liệu hoặc căn cứ được nhận diện hợp lệ.

Editor/Approver phải kiểm tra tính phù hợp và quyền nguồn. Nếu thiếu nguồn bắt buộc hoặc không thể xác minh thông tin trọng yếu, đề xuất được trả về nháp, ghi rõ lý do và yêu cầu bổ sung. **Không có quyền miễn yêu cầu truy vết của AI hoặc tự chấp thuận nội dung chưa có căn cứ.**

#### 6.2.6. Quy tắc phiên bản và phân quyền

**Quản lý bản chụp phiên bản**

- Bản chụp được tạo tại thời điểm gửi duyệt và không được chỉnh sửa trực tiếp.
- Bài nháp gốc vẫn thuộc quyền quản lý của chủ sở hữu.
- Bản chụp phục vụ duyệt phải được kiểm soát truy cập riêng, chỉ cho phép Editor/Approver đang phụ trách và có thẩm quyền xem nội dung.
- Khi thay đổi người phụ trách, quyền truy cập bản chụp được chuyển tương ứng; người không còn phụ trách không được tiếp tục truy cập nội dung chỉ dựa trên phân công trước đó.

**Chống xung đột phiên bản**

- Hệ thống phải ghi nhận mã phiên bản tại thời điểm gửi duyệt.
- Khi người duyệt đưa ra quyết định, hệ thống đối chiếu bản chụp đã gửi với **revision đề xuất** và kiểm tra revision đó chưa bị thay đổi. Không so nhầm với phiên bản đang được công bố trước đó, vốn vẫn được phép tồn tại song song.
- Nếu revision đề xuất đã bị sửa sau khi trình duyệt, hệ thống phải từ chối công bố và thông báo xung đột phiên bản.
- Nội dung thay đổi phải được trình duyệt lại dưới phiên bản mới.
- Không được sử dụng quyết định duyệt của phiên bản cũ để công bố nội dung mới.

**Kiểm soát quyền**

- Tác giả không được tự duyệt bài do mình tạo.
- Editor/Approver chỉ được xử lý bài thuộc phạm vi quyền được cấp.
- Manager chỉ được điều phối người phụ trách trong phạm vi quản lý. Việc điều phối không tự động cấp quyền đọc nội dung bài hoặc nguồn riêng tư.
- Quyền đối với tệp và hồ sơ nguồn được kiểm tra độc lập với quyền truy cập bài tri thức.
- Việc gửi duyệt hoặc nhận duyệt không được tự động cấp quyền tải xuống hoặc chia sẻ tài liệu nguồn.
- Mọi thao tác kiểm tra và chuyển trạng thái phải được thực hiện tại máy chủ, không phụ thuộc riêng vào giao diện.

#### 6.2.7. Nhánh thay thế và ngoại lệ

**TH-01 — Bài thiếu thông tin tối thiểu**

Nếu bài chưa đáp ứng điều kiện gửi duyệt, hệ thống thông báo thông tin cần bổ sung và giữ bài ở trạng thái nháp.

**TH-02 — Thiếu nguồn tham khảo bắt buộc**

Nếu bài thiếu nguồn cần thiết để xác minh, hệ thống yêu cầu bổ sung; người duyệt không được công bố bài thiếu căn cứ quan trọng. Bản nháp vẫn được lưu.

**TH-03 — Không có Editor/Approver phù hợp**

Nếu không có người duyệt đủ thẩm quyền, yêu cầu được giữ trong trạng thái chờ phân công. Hệ thống không tự động mở rộng quyền hoặc chuyển bài sang người không đủ thẩm quyền.

**TH-04 — Hai Editor cùng nhận một bài**

Nếu nhiều người thực hiện nhận cùng một yêu cầu tại cùng thời điểm, hệ thống chỉ cho phép một thao tác nhận thành công. Những thao tác còn lại nhận được thông báo bài đã có người phụ trách.

**TH-05 — Người duyệt là tác giả**

Hệ thống từ chối thao tác nhận duyệt hoặc quyết định công bố nếu người thực hiện đồng thời là tác giả của bài.

**TH-06 — Người duyệt từ chối bài**

Bài được trả về nháp kèm góp ý và lý do. Lịch sử phiên bản đã gửi duyệt vẫn được bảo toàn.

**TH-07 — Tác giả thay đổi nội dung sau khi gửi**

Nếu revision đề xuất đã thay đổi so với bản chụp đã gửi duyệt, hệ thống không cho phép công bố revision đó. Nội dung thay đổi phải được trình lại dưới phiên bản mới.

**TH-08 — Người duyệt không có quyền truy cập nguồn**

Hệ thống không tự động cấp quyền mở tệp hoặc hồ sơ nguồn. Nếu nguồn cần thiết cho việc xác minh nhưng người duyệt không thể truy cập, bài phải được yêu cầu bổ sung căn cứ có thể kiểm tra hoặc xử lý lại theo quyền phù hợp.

**TH-09 — Người duyệt không thể tiếp tục xử lý**

Manager được phép điều phối lại người phụ trách sang Editor/Approver khác đủ thẩm quyền. Việc thay đổi phải ghi nhận người thực hiện, thời điểm và lý do. Quyết định điều phối không làm thay đổi nội dung hoặc phiên bản đã gửi.

**TH-10 — Đề nghị thu hẹp phạm vi bài đã công bố**

Tác giả gửi đề nghị nêu phạm vi hiện hành, phạm vi muốn chuyển tới và lý do. Editor/Approver có thẩm quyền chấp thuận hoặc từ chối. Nếu chấp thuận, hệ thống mới áp dụng quyền mới, cập nhật chỉ mục tìm kiếm và ghi nhận người quyết định, thời điểm, lý do; nếu từ chối, phạm vi hiện hành được giữ nguyên. Không xóa lịch sử phiên bản và quyết định công bố trước đó.

#### 6.2.8. Thông tin truy vết và hậu kiểm

Đối với mỗi lượt gửi duyệt, hệ thống phải lưu thông tin đủ để xác định:

- Bài tri thức và phiên bản được trình duyệt.
- Người gửi và thời điểm gửi.
- Người nhận duyệt và thời điểm nhận.
- Người quyết định và thời điểm quyết định.
- Kết quả chấp thuận hoặc từ chối.
- Lý do từ chối hoặc yêu cầu bổ sung nguồn nếu có.
- Phạm vi công bố được chấp thuận.
- Thời điểm công bố thực tế.

Thông tin truy vết phải gắn với đúng phiên bản và không bị ghi đè khi bài được cập nhật hoặc trình duyệt lại.

#### 6.2.9. Tiêu chí chấp nhận

**`KNW-AC-02` — Tiêu chí chấp nhận gốc:**

Bản công bố phải đúng phiên bản được duyệt và truy vết được người quyết định.

**Các trường hợp kiểm thử bổ sung theo `KNW-RQ-CORE-02`:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF02-01` | Tác giả gửi bài có phạm vi Department hoặc Company | Hệ thống tạo bản chụp và đưa yêu cầu vào hàng đợi phù hợp |
| `TC-MF02-02` | Tác giả gửi bài có phạm vi Private | Không đưa bài vào hàng đợi duyệt; chỉ chủ sở hữu được truy cập |
| `TC-MF02-03` | Editor không có thẩm quyền xem yêu cầu duyệt | Không hiển thị nội dung hoặc cho phép nhận bài |
| `TC-MF02-04` | Hai Editor đồng thời nhận cùng một bài | Chỉ một người nhận thành công |
| `TC-MF02-05` | Tác giả cố gắng tự duyệt bài của mình | Hệ thống từ chối thao tác |
| `TC-MF02-06` | Người duyệt từ chối bài | Bài trở về nháp và lưu đầy đủ lý do |
| `TC-MF02-07` | Bài còn thiếu nguồn cần thiết để xác minh | Không công bố; giữ bản nháp và yêu cầu bổ sung nguồn |
| `TC-MF02-08` | Phiên bản bài thay đổi sau khi gửi duyệt | Hệ thống phát hiện xung đột và không công bố phiên bản chưa được duyệt |
| `TC-MF02-09` | Người duyệt chấp thuận bài hợp lệ | Công bố đúng bản chụp đã duyệt, ghi nhận người quyết định và thời điểm công bố |
| `TC-MF02-10` | Bài có liên kết đến nguồn riêng tư | Không tự động mở rộng quyền truy cập nguồn |
| `TC-MF02-11` | Manager điều phối lại người phụ trách | Ghi nhận người thực hiện, thời điểm và lý do; không thay đổi bản chụp |
| `TC-MF02-12` | Tác giả đề nghị chuyển bài Company về Private | Quyền cũ giữ nguyên trong khi chờ duyệt; nếu được chấp thuận mới thu hẹp và cập nhật tìm kiếm, nếu từ chối giữ nguyên phạm vi |

Các trường hợp kiểm thử phải được thực hiện ở cả giao diện và phía máy chủ, bao gồm URL trực tiếp và RPC khi phù hợp.

### 6.3. KNW-MF-03 — Tìm và đọc tri thức nội bộ

#### 6.3.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-03` |
| Tên luồng | Tìm và đọc tri thức nội bộ |
| Yêu cầu chức năng | `KNW-FR-03` |
| Hợp đồng nghiệp vụ | `KNW-RQ-CORE-03` |
| Tiêu chí chấp nhận | `KNW-AC-03` |
| Tác nhân chính | Người đọc |
| Kích hoạt | Người dùng cần tìm thông tin hoặc hướng dẫn nghiệp vụ |
| Tiền điều kiện | Người dùng có quyền truy cập ít nhất một phạm vi tri thức phù hợp |

#### 6.3.2. Mô tả nghiệp vụ

Chức năng cho phép người dùng tìm kiếm, lựa chọn và đọc các bài tri thức nội bộ đã công bố trong phạm vi quyền truy cập của mình.

Người dùng có thể nhập từ khóa hoặc chọn chủ đề để tìm bài. Hệ thống phải kiểm tra quyền truy cập, trạng thái hiệu lực và phiên bản trước khi truy xuất, xếp hạng và hiển thị kết quả.

Khi mở bài, người dùng được xem nội dung của phiên bản hiện hành, thông tin nguồn liên quan và các tài liệu tham khảo mà mình có quyền truy cập.

Chức năng tìm kiếm thông thường thuộc `KNW-MF-03`. Khả năng tìm tri thức theo câu hỏi tự nhiên bằng mô hình AI được đặc tả riêng tại `KNW-MF-06`.

#### 6.3.3. Luồng nghiệp vụ chính

1. Người đọc mở chức năng tìm kiếm tri thức nội bộ.

2. Người đọc nhập từ khóa hoặc chọn chủ đề. Người dùng có thể sử dụng bộ lọc ngôn ngữ nếu được hỗ trợ.

3. Hệ thống xác định phạm vi tìm kiếm dựa trên quyền truy cập của người dùng, chủ đề, công ty, ngôn ngữ và trạng thái hiệu lực của bài.

4. Hệ thống chỉ truy xuất và xếp hạng những bài và phiên bản mà người dùng có quyền đọc. Bài nháp, bài đang chờ duyệt, phiên bản cũ và bài không còn hiệu lực không được đưa vào kết quả tìm kiếm thông thường.

5. Hệ thống hiển thị các kết quả phù hợp, bao gồm thông tin nhận diện bài, chủ đề, đoạn nội dung liên quan, **phiên bản hiện hành và thời điểm công bố/cập nhật phiên bản** trong phạm vi được phép.

6. Người đọc chọn một kết quả để mở bài.

7. Hệ thống kiểm tra lại quyền truy cập, trạng thái và phiên bản trước khi trả nội dung bài.

8. Hệ thống hiển thị nội dung bài cùng thông tin người chịu trách nhiệm, phiên bản hiện hành và các nguồn tham khảo được phép truy cập.

9. Người đọc có thể mở nguồn tham khảo. Hệ thống kiểm tra riêng quyền đối với từng tệp, bài hoặc hồ sơ nguồn trước khi cho phép xem hoặc tải xuống.

10. Sau khi đọc, người dùng có thể gửi phản hồi về mức độ hữu ích của bài.

**Hậu điều kiện:** Người dùng tìm và đọc được bài tri thức phù hợp với quyền truy cập, phiên bản hiện hành và ngữ cảnh nguồn; phản hồi được ghi nhận khi người dùng thực hiện.

#### 6.3.4. Dữ liệu và ràng buộc

Theo `KNW-RQ-CORE-03`, chức năng phải sử dụng và kiểm soát các thành phần sau:

| Thành phần | Yêu cầu |
| --- | --- |
| Truy vấn (`query`) | Tiếp nhận từ khóa hoặc chủ đề tìm kiếm |
| Bài tri thức (`published articles`) | Chỉ đưa bài đã công bố và còn hiệu lực vào kết quả thông thường |
| Ngôn ngữ (`locale`) | Xử lý ngữ cảnh ngôn ngữ khi truy xuất và hiển thị kết quả |
| Phiên bản và thời điểm | Xác định phiên bản hiện hành và thời điểm công bố/cập nhật được phép hiển thị |
| Phân quyền (`ACL`) | Kiểm tra quyền trước khi truy xuất và xếp hạng kết quả |
| Nguồn tham khảo | Hiển thị và cho phép mở nguồn theo quyền truy cập độc lập |

**Kiểm soát quyền truy cập**

- Phạm vi `Private`: Chỉ chủ sở hữu được truy cập theo chính sách phân quyền.
- Phạm vi `Department`: Chỉ người dùng thuộc phòng ban tương ứng và có quyền phù hợp được truy cập.
- Phạm vi `Company`: Chỉ người dùng thuộc công ty tương ứng và có quyền phù hợp được truy cập.
- Bài nháp và bài đang chờ duyệt không được hiển thị cho người chỉ có quyền đọc bài công bố.
- Bài hoặc chủ đề ngoài phạm vi quyền không được làm lộ tiêu đề, đoạn trích, điểm xếp hạng hoặc gợi ý nội dung.
- Việc kiểm tra quyền phải thực hiện tại máy chủ, trước bước truy xuất và xếp hạng; không chỉ ẩn kết quả trên giao diện.
- Quyền truy cập phải được kiểm tra lại khi mở bài qua URL trực tiếp hoặc phương thức RPC.

**Quản lý phiên bản**

- Tìm kiếm thông thường trả về phiên bản hiện hành đã được công bố.
- Phiên bản cũ và phiên bản đang chỉnh sửa không xuất hiện như kết quả tìm kiếm hiện hành.
- Người có quyền xem lịch sử theo `ROLE_MATRIX.md` có thể truy cập phiên bản cũ qua `KNW-MF-04`; quyền đọc bài hiện hành không mặc nhiên cho phép đọc mọi phiên bản lịch sử.
- Phiên bản cũ phải được đánh dấu rõ là không còn hiệu lực khi được mở từ lịch sử.
- Việc xem phiên bản cũ không được khôi phục những quyền truy cập đã bị thu hồi.

**Kiểm soát nguồn tham khảo**

- Quyền đọc bài Knowledge và quyền truy cập tài liệu nguồn là độc lập.
- Việc bài được công bố không tự động mở rộng quyền truy cập các tệp hoặc hồ sơ nguồn.
- Người dùng không có quyền đối với nguồn không được xem hoặc tải nội dung nguồn đó.
- Việc hiển thị thông tin nguồn không được làm lộ dữ liệu bị giới hạn.

#### 6.3.5. Phản hồi chất lượng bài viết

Người dùng có quyền đọc bài được phép đánh giá mức độ hữu ích của bài viết.

Phương án phản hồi được xác định như sau:

1. Người dùng chọn một trong hai mức đánh giá: **Hữu ích** hoặc **Không hữu ích**.
2. Khi chọn Không hữu ích, người dùng có thể cung cấp lý do, ví dụ: nội dung lỗi thời, khó hiểu hoặc chưa chính xác.
3. Mỗi người dùng có một phản hồi hiện hành cho mỗi bài và có thể cập nhật phản hồi của mình.
4. Hệ thống lưu người phản hồi, bài được đánh giá, phiên bản liên quan, thời điểm, kết quả và lý do nếu có.
5. Khi nhận phản hồi Không hữu ích, hệ thống thông báo cho chủ sở hữu bài để xem xét.
6. Phản hồi không tự động sửa nội dung, thu hồi bài hoặc thay đổi trạng thái công bố.
7. Nếu chủ sở hữu quyết định cập nhật bài, việc sửa đổi và công bố phiên bản mới phải tuân thủ `KNW-MF-04` và quy trình duyệt tương ứng tại `KNW-MF-02`.

Chức năng phản hồi không bao gồm hệ thống bình luận công khai, đánh giá sao hoặc quy trình xử lý khiếu nại nhiều cấp.

#### 6.3.6. Nhánh thay thế và ngoại lệ

**TH-01 — Không tìm thấy kết quả**

Nếu không có bài phù hợp trong phạm vi được phép, hệ thống thông báo không tìm thấy kết quả và thể hiện phạm vi hoặc bộ lọc đã sử dụng.

Thông báo không được tiết lộ sự tồn tại của bài hoặc chủ đề mà người dùng không có quyền truy cập.

**TH-02 — Người dùng không có quyền xem bài**

Nếu người dùng cố truy cập bài không thuộc phạm vi quyền, hệ thống từ chối truy cập. Việc biết URL hoặc mã bài không làm phát sinh quyền đọc.

**TH-03 — Bài đang ở trạng thái nháp hoặc chờ duyệt**

Bài không được xuất hiện trong kết quả tìm kiếm thông thường của người chỉ có quyền đọc bài công bố.

**TH-04 — Bài đã được lưu trữ hoặc không còn hiệu lực**

Bài không xuất hiện như một hướng dẫn hiện hành. Việc xem lịch sử và tham chiếu bài được xử lý theo chính sách tại `KNW-MF-04` và `KNW-MF-05`.

**TH-05 — Người đọc không có quyền mở nguồn tham khảo**

Hệ thống từ chối thao tác mở hoặc tải nguồn đó nhưng vẫn cho phép đọc bài nếu người dùng có quyền đối với nội dung bài.

**TH-06 — Quyền truy cập thay đổi trong lúc tìm kiếm**

Nếu quyền của người dùng bị thay đổi hoặc thu hồi sau khi nhận kết quả, hệ thống phải kiểm tra lại trước khi mở bài hoặc nguồn. Không được sử dụng kết quả tìm kiếm cũ để vượt qua quyền hiện tại.

**TH-07 — Phiên bản bài thay đổi**

Nếu bài có phiên bản hiện hành mới trước khi người dùng mở kết quả, hệ thống phải truy cập đúng phiên bản còn hiệu lực theo quyền hiện tại; không tự hiển thị nội dung nháp hoặc phiên bản đã bị thay thế.

**TH-08 — Người dùng gửi phản hồi Không hữu ích**

Hệ thống lưu phản hồi và thông báo cho chủ sở hữu. Bài vẫn giữ nguyên trạng thái công bố cho đến khi có thao tác thay đổi hợp lệ.

**TH-09 — Chức năng AI không khả dụng**

Nếu chức năng tìm kiếm AI tại `KNW-MF-06` không khả dụng, người dùng vẫn có thể tiếp tục sử dụng tìm kiếm từ khóa và chủ đề của `KNW-MF-03`.

#### 6.3.7. Ranh giới tích hợp với KNW-MF-06

`KNW-MF-03` chịu trách nhiệm cho chức năng tìm kiếm và đọc tri thức thông thường.

`KNW-MF-06` chịu trách nhiệm cho chức năng tìm tri thức theo câu hỏi tự nhiên bằng mô hình AI được huấn luyện hoặc fine-tune.

Khi người dùng yêu cầu gợi ý AI tại giao diện tìm kiếm, hệ thống chuyển yêu cầu tới chức năng `KNW-MF-06` theo quyền và phiên bản hiện tại.

Kết quả gợi ý từ AI chỉ được phép dẫn đến bài hoặc đoạn tri thức mà người dùng có quyền truy cập. Đường dẫn mở bài phải trỏ tới đúng phiên bản được phép.

Việc tích hợp AI không thay thế các bước kiểm tra quyền, trạng thái hiệu lực và phiên bản của chức năng đọc tri thức.

#### 6.3.8. Tiêu chí chấp nhận

**`KNW-AC-03` — Tiêu chí chấp nhận gốc:**

Kết quả tìm kiếm không được làm lộ nội dung bài nháp hoặc chủ đề bị giới hạn.

**Các trường hợp kiểm thử bổ sung:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF03-01` | Người dùng tìm bằng từ khóa hoặc chủ đề | Trả về các bài phù hợp trong phạm vi quyền |
| `TC-MF03-02` | Reader tìm kiếm bài nháp hoặc bài chờ duyệt | Không trả về bài hoặc nội dung bị giới hạn |
| `TC-MF03-03` | Người dùng tìm kiếm bài Private của người khác | Không làm lộ tiêu đề, đoạn trích, điểm xếp hạng hoặc gợi ý |
| `TC-MF03-04` | Người dùng tìm kiếm bài thuộc phòng ban hoặc công ty khác | Không trả về dữ liệu ngoài phạm vi quyền |
| `TC-MF03-05` | Bài có nhiều phiên bản | Chỉ phiên bản hiện hành xuất hiện trong kết quả thông thường |
| `TC-MF03-06` | Người có quyền xem phiên bản cũ qua MF04 | Hiển thị được lịch sử và đánh dấu phiên bản không còn hiệu lực |
| `TC-MF03-07` | Người dùng mở bài qua URL trực tiếp khi không có quyền | Máy chủ từ chối truy cập |
| `TC-MF03-08` | Người dùng có quyền đọc bài nhưng không có quyền đối với file nguồn | Đọc được bài nhưng không mở hoặc tải được nguồn |
| `TC-MF03-09` | Không có kết quả phù hợp | Thông báo rõ phạm vi tìm mà không tiết lộ dữ liệu bị giới hạn |
| `TC-MF03-10` | Quyền truy cập bị thu hồi sau khi tìm kiếm | Không thể tiếp tục mở bài hoặc nguồn bằng kết quả cũ |
| `TC-MF03-11` | Người dùng gửi phản hồi Không hữu ích | Lưu phản hồi, thông báo cho chủ sở hữu; không tự động thay đổi trạng thái bài |
| `TC-MF03-12` | Chức năng AI không khả dụng | Tìm kiếm thông thường vẫn hoạt động |

Kiểm thử phân quyền phải bao gồm truy cập qua giao diện, URL trực tiếp và các phương thức phía máy chủ phù hợp.

### 6.4. KNW-MF-04 — Cập nhật và đối chiếu phiên bản bài

#### 6.4.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-04` |
| Tên luồng | Cập nhật và đối chiếu phiên bản bài |
| Yêu cầu chức năng | `KNW-FR-04` |
| Hợp đồng nghiệp vụ | `KNW-RQ-CORE-04` |
| Tiêu chí chấp nhận | `KNW-AC-04` |
| Tác nhân chính | Tác giả, Editor/Approver |
| Kích hoạt | Kiến thức hoặc quy trình nghiệp vụ thay đổi |
| Tiền điều kiện | Bài tri thức đã tồn tại và người thực hiện có quyền chỉnh sửa trong phạm vi được cấp |

#### 6.4.2. Mô tả nghiệp vụ

Chức năng cho phép người có thẩm quyền cập nhật nội dung bài tri thức, đối chiếu sự khác biệt giữa các phiên bản, lưu lịch sử thay đổi và khôi phục nội dung từ phiên bản cũ khi cần.

Mỗi phiên bản phải có mã định danh riêng, thông tin tác giả, thời điểm, nội dung và lý do thay đổi. Hệ thống phải duy trì mối liên hệ giữa phiên bản hiện hành và các phiên bản trước đó.

Việc cập nhật không được ghi đè nội dung lịch sử. Khi bản sửa chưa được phê duyệt, phiên bản đã công bố trước đó vẫn được phục vụ cho người đọc có quyền.

#### 6.4.3. Luồng nghiệp vụ chính

1. Tác giả hoặc người có quyền chỉnh sửa mở một bài tri thức đã tồn tại.
2. Hệ thống xác định và hiển thị phiên bản hiện hành của bài.
3. Người thực hiện chọn chức năng tạo bản sửa từ phiên bản hiện hành.
4. Hệ thống tạo một phiên bản nháp mới, giữ nguyên phiên bản hiện hành đã công bố.
5. Người thực hiện chỉnh sửa nội dung và ghi lý do thay đổi.
6. Người thực hiện sử dụng chức năng đối chiếu để xem sự khác biệt giữa bản sửa và phiên bản đã công bố.
7. Hệ thống kiểm tra quyền chỉnh sửa, tính hợp lệ của nội dung và phiên bản.
8. Đối với bản sửa cần chia sẻ trong phạm vi Department hoặc Company, tác giả gửi phiên bản mới qua quy trình duyệt `KNW-MF-02`.
9. Khi phiên bản được chấp thuận, hệ thống công bố đúng phiên bản đã duyệt, cập nhật phiên bản hiện hành và ghi nhận liên kết thay thế phiên bản trước.
10. Hệ thống lưu lịch sử các phiên bản, người thực hiện, thời điểm và lý do thay đổi.

**Hậu điều kiện:**

- Phiên bản mới được công bố khi đáp ứng quy trình duyệt tương ứng.
- Các phiên bản cũ được bảo toàn để truy vết và đối chiếu.
- Người đọc biết được phiên bản hiện hành và có thể xác định phiên bản đã bị thay thế.

#### 6.4.4. Dữ liệu và quy tắc quản lý phiên bản

Theo `KNW-RQ-CORE-04`, hệ thống phải hỗ trợ lịch sử phiên bản bài, đối chiếu nội dung, thông tin tác giả và phiên bản đích cần khôi phục.

**Quản lý lịch sử**

- Mỗi phiên bản phải có định danh riêng và gắn với bài tri thức tương ứng.
- Hệ thống lưu nội dung, người tạo hoặc chỉnh sửa, thời điểm và lý do thay đổi.
- Phiên bản lịch sử không được bị ghi đè khi xuất hiện phiên bản mới.
- Hệ thống phải xác định được phiên bản nào đang có hiệu lực và phiên bản nào đã bị thay thế.

**Đối chiếu phiên bản**

- Người dùng có quyền được phép so sánh nội dung giữa hai phiên bản.
- Hệ thống hiển thị những phần được thêm, sửa hoặc xóa để hỗ trợ rà soát.
- Việc đối chiếu không tự động thay đổi trạng thái hoặc nội dung của các phiên bản.

**Liên kết phiên bản**

- Liên kết tham chiếu tới một phiên bản cụ thể phải tiếp tục dẫn tới đúng phiên bản đó.
- Khi bài có phiên bản mới, hệ thống không được âm thầm thay nội dung của liên kết phiên bản cũ bằng nội dung mới.
- Khi mở một phiên bản lịch sử, hệ thống phải thể hiện rõ đây không phải phiên bản hiện hành.
- Quyền truy cập **lịch sử** phải được kiểm tra tại thời điểm mở liên kết, kể cả khi người dùng vẫn có quyền đọc bản hiện hành. Bài đã lưu trữ hoặc quyền bị thu hồi phải hiển thị trạng thái không khả dụng nếu người dùng không còn quyền xem lịch sử.

**Kiểm soát cập nhật đồng thời**

- Hệ thống phải kiểm tra phiên bản gốc khi lưu hoặc xác nhận bản sửa.
- Nếu có thay đổi đồng thời làm phát sinh xung đột, hệ thống phải thông báo để người thực hiện đối chiếu và xử lý.
- Không được âm thầm ghi đè thay đổi của người khác.
- Nếu phiên bản đã được gửi duyệt bị thay đổi, nội dung mới phải được trình duyệt lại theo `KNW-MF-02`.

#### 6.4.5. Khôi phục phiên bản cũ

Khi cần sử dụng lại nội dung của một phiên bản lịch sử, người có thẩm quyền có thể chọn chức năng khôi phục.

Quy trình khôi phục:

1. Người thực hiện mở lịch sử phiên bản và chọn phiên bản cần khôi phục.
2. Hệ thống kiểm tra quyền truy cập và quyền thực hiện khôi phục.
3. Hệ thống tạo một revision mới dựa trên nội dung của phiên bản được chọn.
4. Người thực hiện kiểm tra nội dung, nguồn tham khảo và ghi lý do khôi phục.
5. Revision mới được lưu ở trạng thái nháp và không tự động thay thế phiên bản hiện hành đã công bố.
6. Nếu revision mới cần công bố trong phạm vi Department hoặc Company, người thực hiện phải gửi duyệt theo `KNW-MF-02`.
7. Khi được chấp thuận, revision mới trở thành phiên bản hiện hành. Lịch sử và các liên kết tới phiên bản gốc vẫn được bảo toàn.

**Ràng buộc bảo mật khi khôi phục**

- Khôi phục nội dung cũ không đồng nghĩa khôi phục quyền chia sẻ cũ.
- Hệ thống phải áp dụng quyền truy cập hiện tại và kiểm tra lại các nguồn tham khảo liên quan.
- Quyền truy cập hoặc quyền chia sẻ đã bị thu hồi không được tự động kích hoạt trở lại.
- Việc khôi phục không được xóa hoặc thay đổi các bản ghi lịch sử trước đó.

Đối với bài Private, chủ sở hữu có thể tạo revision mới từ phiên bản cũ mà không cần gửi duyệt công bố, với điều kiện bài tiếp tục được giữ trong phạm vi cá nhân. Nếu muốn mở rộng phạm vi chia sẻ, bài phải thực hiện quy trình duyệt tại `KNW-MF-02`.

#### 6.4.6. Nhánh thay thế và ngoại lệ

**TH-01 — Bản sửa chưa được duyệt**

Phiên bản đang công bố trước đó vẫn được phục vụ cho người đọc. Bản sửa chưa duyệt không xuất hiện như phiên bản hiện hành.

**TH-02 — Xung đột chỉnh sửa đồng thời**

Khi nhiều người cùng sửa một bài, hệ thống phát hiện thay đổi phiên bản và yêu cầu đối chiếu. Không tự động ghi đè dữ liệu.

**TH-03 — Bản sửa bị từ chối**

Hệ thống giữ lại thông tin phiên bản đã trình duyệt và lý do từ chối. Tác giả có thể chỉnh sửa và gửi duyệt lại theo `KNW-MF-02`.

**TH-04 — Người dùng không có quyền xem phiên bản lịch sử**

Hệ thống từ chối truy cập, kể cả khi người dùng có liên kết trực tiếp tới phiên bản đó.

**TH-05 — Khôi phục phiên bản cũ**

Hệ thống tạo revision mới, không ghi đè hoặc xóa phiên bản lịch sử được chọn.

**TH-06 — Quyền chia sẻ cũ đã bị thu hồi**

Hệ thống không tự động phục hồi quyền truy cập hoặc phạm vi chia sẻ trước đây khi khôi phục nội dung.

**TH-07 — Nguồn tham khảo của phiên bản cũ không còn khả dụng**

Hệ thống không tự động cấp quyền truy cập nguồn. Người thực hiện phải kiểm tra và xử lý nguồn tham khảo trước khi gửi duyệt hoặc công bố revision mới.

#### 6.4.7. Tiêu chí chấp nhận

**`KNW-AC-04` — Tiêu chí chấp nhận gốc:**

Liên kết lịch sử dẫn tới phiên bản cũ không được âm thầm thay thành nội dung của phiên bản mới.

**Các trường hợp kiểm thử bổ sung:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF04-01` | Tạo bản sửa từ bài đã công bố | Tạo phiên bản nháp mới; phiên bản hiện hành không bị ghi đè |
| `TC-MF04-02` | Chỉnh sửa nội dung và ghi lý do | Lưu được nội dung, người sửa, thời điểm và lý do |
| `TC-MF04-03` | So sánh hai phiên bản | Hiển thị được các phần nội dung khác nhau |
| `TC-MF04-04` | Bản sửa đang chờ duyệt | Phiên bản đã công bố trước đó vẫn phục vụ người đọc |
| `TC-MF04-05` | Phiên bản mới được duyệt | Công bố đúng phiên bản được duyệt và cập nhật phiên bản hiện hành |
| `TC-MF04-06` | Hai người cập nhật đồng thời | Phát hiện xung đột; không âm thầm ghi đè dữ liệu |
| `TC-MF04-07` | Mở liên kết tới phiên bản cũ sau khi có bản mới | Hiển thị đúng nội dung phiên bản cũ và thông báo đây là bản lịch sử |
| `TC-MF04-08` | Khôi phục nội dung phiên bản cũ | Tạo revision mới, giữ nguyên lịch sử và liên kết gốc |
| `TC-MF04-09` | Khôi phục phiên bản từng có quyền chia sẻ đã bị thu hồi | Không tự động khôi phục quyền chia sẻ cũ |
| `TC-MF04-10` | Khôi phục revision để công bố Department hoặc Company | Revision phải qua quy trình duyệt MF-02 |
| `TC-MF04-11` | Người không có quyền mở phiên bản lịch sử qua URL trực tiếp | Máy chủ từ chối truy cập |
| `TC-MF04-12` | Phiên bản cũ chứa liên kết tới nguồn đã mất quyền | Không mở rộng quyền hoặc cho phép truy cập trái phép nguồn |

Các kiểm thử liên quan đến quyền, cập nhật đồng thời và khôi phục phải được xác nhận tại máy chủ; việc ẩn nút trên giao diện không thay thế kiểm soát nghiệp vụ.

### 6.5. KNW-MF-05 — Liên kết, phân loại và lưu trữ tri thức

#### 6.5.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-05` |
| Tên luồng | Liên kết, phân loại và lưu trữ tri thức |
| Yêu cầu chức năng | `KNW-FR-05` |
| Hợp đồng nghiệp vụ | `KNW-RQ-CORE-05` |
| Tiêu chí chấp nhận | `KNW-AC-05` |
| Tác nhân chính | Tác giả, Editor/Approver |
| Tác nhân hỗ trợ | Manager |
| Kích hoạt | Cần tổ chức lại kho tri thức hoặc lưu trữ bài không còn hiệu lực |
| Tiền điều kiện | Bài tri thức đã tồn tại và người thực hiện có quyền thao tác phù hợp |

#### 6.5.2. Mô tả nghiệp vụ

Chức năng hỗ trợ tổ chức kho tri thức bằng chủ đề, từ khóa và liên kết giữa các bài; đồng thời quản lý việc lưu trữ những bài không còn được sử dụng làm hướng dẫn hiện hành.

Hệ thống phải duy trì trạng thái hiệu lực của bài và bảo vệ các tham chiếu lịch sử khi nội dung được thay đổi hoặc lưu trữ.

Việc lưu trữ không đồng nghĩa với xóa bài hoặc xóa lịch sử phiên bản.

Đối với bài thuộc phạm vi Department hoặc Company, tác giả có thể đề nghị lưu trữ nhưng quyết định lưu trữ phải được Editor/Approver có thẩm quyền chấp thuận. Đối với bài Private, chủ sở hữu được phép tự lưu trữ trong phạm vi cá nhân.

#### 6.5.3. Luồng nghiệp vụ chính

1. Editor/Approver hoặc người dùng có quyền phù hợp mở chức năng quản lý tri thức.

2. Hệ thống hiển thị các bài, chủ đề, từ khóa và liên kết thuộc phạm vi quyền của người dùng.

3. Người thực hiện rà soát cách phân loại bài, các bài liên quan và các liên kết đang tồn tại.

4. Hệ thống hỗ trợ phát hiện liên kết trùng, liên kết không hợp lệ hoặc liên kết dẫn đến bài không còn khả dụng.

5. Người có quyền chỉnh sửa cập nhật chủ đề, từ khóa và các liên kết liên quan. Hệ thống kiểm tra dữ liệu và quyền trước khi lưu.

6. Khi phát hiện bài không còn hiệu lực, tác giả hoặc người có quyền phù hợp đề nghị lưu trữ bài, kèm lý do và bài thay thế nếu có.

7. Đối với bài Department hoặc Company, Editor/Approver có thẩm quyền kiểm tra đề nghị lưu trữ, phiên bản hiện hành, lý do, các tham chiếu đến bài và bài thay thế được đề xuất.

8. Editor/Approver quyết định chấp thuận hoặc từ chối đề nghị lưu trữ.

9. Nếu được chấp thuận, hệ thống chuyển bài sang trạng thái lưu trữ, ghi nhận quyết định và cập nhật trạng thái của các liên kết tham chiếu.

10. Hệ thống cập nhật điều hướng, kết quả tìm kiếm và nguồn dữ liệu phục vụ AI để bài lưu trữ không tiếp tục được sử dụng như hướng dẫn hiện hành.

**Hậu điều kiện:**

- Bài tri thức được phân loại và liên kết phù hợp với quyền truy cập.
- Bài được lưu trữ có trạng thái hiệu lực rõ ràng, lý do và lịch sử quyết định.
- Các tham chiếu đến bài lưu trữ được xử lý an toàn.
- Bài lưu trữ không còn được sử dụng như nguồn hướng dẫn hiện hành trong tìm kiếm thông thường hoặc AI.

#### 6.5.4. Quy tắc phân loại và liên kết tri thức

**Phân loại bài**

- Mỗi bài phải có chủ đề phù hợp với danh mục phân loại được quản lý.
- Hệ thống hỗ trợ gắn từ khóa để phục vụ tìm kiếm và tổ chức nội dung.
- Người dùng chỉ được thay đổi phân loại của bài khi có quyền chỉnh sửa tương ứng.
- Việc thay đổi chủ đề hoặc từ khóa không tự động mở rộng quyền truy cập bài.
- Khi phân loại thay đổi, dữ liệu tìm kiếm và điều hướng phải được cập nhật phù hợp.

**Liên kết giữa các bài**

- Hệ thống hỗ trợ thiết lập liên kết đến những bài tri thức có liên quan.
- Mỗi liên kết phải xác định được bài nguồn và bài đích.
- Hệ thống phải kiểm tra các liên kết trùng hoặc không còn hợp lệ.
- Liên kết không được tạo ra quyền truy cập mới đối với bài đích.
- Quyền truy cập bài đích phải được kiểm tra tại thời điểm người dùng mở liên kết.
- Hệ thống phải xác định được những bài đang tham chiếu đến một bài cụ thể (*inbound references*) để phục vụ kiểm tra khi lưu trữ.

**Liên kết không khả dụng**

Khi liên kết trỏ đến bài đã lưu trữ, không còn tồn tại hoặc người dùng không có quyền truy cập, hệ thống phải xử lý liên kết ở trạng thái không khả dụng cho người không đủ quyền. Định danh đích liên kết lịch sử vẫn được giữ nguyên; chỉ người có quyền xem lịch sử mới có thể mở nội dung cũ và được cảnh báo về trạng thái đã lưu trữ.

Hệ thống không được tự động trích xuất nội dung cũ hoặc tiết lộ thông tin của bài mà người dùng không có quyền truy cập.

#### 6.5.5. Quy tắc lưu trữ bài tri thức

**Đề nghị lưu trữ**

- Người có quyền được phép đề nghị lưu trữ bài không còn hiệu lực.
- Đề nghị phải có lý do.
- Bài thay thế có thể được đề xuất nhưng không bắt buộc.
- Nếu có bài thay thế, hệ thống phải kiểm tra bài được chọn có tồn tại và có trạng thái phù hợp.
- Bài đang được tham chiếu vẫn có thể được đề nghị lưu trữ; hệ thống phải thể hiện các tham chiếu liên quan để người duyệt xem xét.

**Phê duyệt lưu trữ**

- Đối với bài Department hoặc Company, chỉ Editor/Approver có thẩm quyền mới được quyết định chấp thuận hoặc từ chối đề nghị lưu trữ.
- Tác giả không được tự duyệt đề nghị lưu trữ bài do mình tạo.
- Người duyệt phải kiểm tra phiên bản hiện hành và phạm vi quyền trước khi quyết định.
- Nếu từ chối, bài giữ nguyên trạng thái hiện hành và hệ thống lưu lý do từ chối.
- Nếu chấp thuận, hệ thống ghi nhận người quyết định, thời điểm, lý do và phiên bản bài được lưu trữ.

**Sau khi lưu trữ**

- Bài được chuyển sang trạng thái `Archived`.
- Nội dung và lịch sử phiên bản được giữ lại theo chính sách lưu trữ.
- Bài không còn xuất hiện như nội dung hướng dẫn hiện hành.
- Các liên kết tham chiếu phải thể hiện trạng thái bài không còn khả dụng; nếu có bài thay thế hợp lệ, hệ thống có thể cung cấp đường dẫn tới bài thay thế cho người có quyền.
- Không được tự động chuyển người dùng đến bài thay thế nếu việc đó làm lộ dữ liệu ngoài phạm vi quyền.

**Kiểm soát nguồn dữ liệu AI**

- Bài lưu trữ không được AI sử dụng như hướng dẫn hiện hành.
- Hệ thống phải cập nhật hoặc loại bỏ bài lưu trữ khỏi tập dữ liệu truy xuất hiện hành của AI.
- Nếu chỉ mục tìm kiếm hoặc dữ liệu truy xuất AI chưa cập nhật kịp, hệ thống vẫn phải kiểm tra trạng thái hiệu lực và quyền tại thời điểm sử dụng.
- Không được sử dụng dữ liệu truy xuất cũ để bỏ qua trạng thái lưu trữ của bài gốc.

#### 6.5.6. Nhánh thay thế và ngoại lệ

**TH-01 — Phát hiện liên kết trùng hoặc hỏng**

Hệ thống thông báo liên kết cần kiểm tra và không tự động thay thế bằng nội dung khác khi chưa có căn cứ phù hợp.

**TH-02 — Bài đang được tham chiếu**

Hệ thống hiển thị thông tin các tham chiếu liên quan cho người có thẩm quyền. Việc lưu trữ vẫn có thể được thực hiện sau khi đánh giá ảnh hưởng; các tham chiếu phải được giữ và thể hiện trạng thái phù hợp.

**TH-03 — Không có bài thay thế**

Hệ thống cho phép tiếp tục quy trình lưu trữ nếu các điều kiện khác được đáp ứng. Việc không có bài thay thế không phải là lý do bắt buộc để từ chối lưu trữ.

**TH-04 — Đề nghị lưu trữ bị từ chối**

Bài giữ nguyên trạng thái hiệu lực. Hệ thống lưu người từ chối, thời điểm và lý do.

**TH-05 — Liên kết tới bài đã lưu trữ**

Hệ thống hiển thị liên kết không còn khả dụng cho mục đích sử dụng hiện hành; không tự động trích nội dung cũ.

**TH-06 — Người dùng không còn quyền truy cập bài đích**

Hệ thống không tiết lộ nội dung, đoạn trích hoặc thông tin bị giới hạn của bài đích. Liên kết không tự cấp lại quyền đã bị thu hồi.

**TH-07 — Chỉ mục AI chưa cập nhật**

Hệ thống phải loại bài đã lưu trữ khỏi kết quả hướng dẫn hiện hành bằng kiểm tra trạng thái và quyền ở phía máy chủ, kể cả khi dữ liệu chỉ mục chưa được đồng bộ.

**TH-08 — Xung đột phiên bản khi lưu trữ**

Nếu phiên bản hiện hành thay đổi trong quá trình rà soát, hệ thống không được lưu trữ dựa trên quyết định áp dụng cho phiên bản cũ mà chưa được kiểm tra lại.

**TH-09 — Chủ sở hữu lưu trữ bài Private**

Chủ sở hữu có thể trực tiếp lưu trữ bài Private. Hệ thống vẫn phải lưu lý do, thời điểm và bảo toàn các tham chiếu lịch sử phù hợp.

#### 6.5.7. Tiêu chí chấp nhận

**`KNW-AC-05` — Tiêu chí chấp nhận gốc:**

Bài tri thức đã lưu trữ không được AI sử dụng như hướng dẫn hiện hành.

**Các trường hợp kiểm thử bổ sung theo `KNW-RQ-CORE-05`:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF05-01` | Người có quyền cập nhật chủ đề và từ khóa | Cập nhật thành công, không tự mở rộng quyền truy cập |
| `TC-MF05-02` | Tạo liên kết trùng hoặc không hợp lệ | Hệ thống phát hiện và thông báo phù hợp |
| `TC-MF05-03` | Người dùng mở liên kết tới bài ngoài phạm vi quyền | Không được truy cập hoặc làm lộ nội dung bài đích |
| `TC-MF05-04` | Tác giả đề nghị lưu trữ bài Company hoặc Department | Yêu cầu được chuyển đến người duyệt có thẩm quyền |
| `TC-MF05-05` | Tác giả cố tự duyệt lưu trữ bài đã chia sẻ | Hệ thống từ chối thao tác |
| `TC-MF05-06` | Đề nghị lưu trữ không có bài thay thế | Vẫn được xử lý nếu đáp ứng các điều kiện khác |
| `TC-MF05-07` | Lưu trữ bài đang có liên kết tham chiếu | Giữ được tham chiếu và hiển thị trạng thái không còn khả dụng |
| `TC-MF05-08` | Editor từ chối đề nghị lưu trữ | Bài giữ nguyên trạng thái và lưu lý do từ chối |
| `TC-MF05-09` | Bài đã được duyệt lưu trữ | Lưu trạng thái, phiên bản, người quyết định và thời điểm |
| `TC-MF05-10` | Người dùng tìm kiếm thông thường sau khi bài được lưu trữ | Bài không xuất hiện như hướng dẫn hiện hành |
| `TC-MF05-11` | AI truy xuất dữ liệu khi bài đã lưu trữ nhưng chỉ mục chưa cập nhật | Bài bị loại khỏi kết quả hướng dẫn hiện hành |
| `TC-MF05-12` | Chủ sở hữu lưu trữ bài Private | Lưu trữ trong phạm vi cá nhân và giữ lịch sử liên quan |
| `TC-MF05-13` | Có thay đổi phiên bản trước khi xác nhận lưu trữ | Phát hiện xung đột và yêu cầu kiểm tra lại |

Các kiểm thử liên quan đến quyền truy cập, chuyển trạng thái, liên kết và dữ liệu AI phải được thực hiện tại máy chủ, không chỉ ở giao diện.

### 6.6. KNW-MF-06 — Tìm tri thức theo câu hỏi có phiên bản và quyền

#### 6.6.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-06` |
| Tên luồng | Tìm tri thức theo câu hỏi có phiên bản và quyền |
| Yêu cầu chức năng | `KNW-FR-06` |
| Nhóm yêu cầu AI | `KNW-AI-01-RQ-01..10` |
| Tiêu chí chấp nhận | `KNW-AC-06` |
| Tác nhân chính | Người đọc có quyền truy cập tri thức |
| Tác nhân liên quan | Editor/Approver, người quản lý theo phạm vi quyền |
| Kích hoạt | Người dùng yêu cầu gợi ý tri thức bằng AI tại `KNW-MF-03` |
| Tiền điều kiện vận hành | Dữ liệu đáp ứng yêu cầu, model đã được huấn luyện và đánh giá, checkpoint được triển khai nội bộ, người dùng có quyền truy cập nguồn |

#### 6.6.2. Mô tả nghiệp vụ

Chức năng cho phép người dùng nhập câu hỏi bằng ngôn ngữ tự nhiên để tìm các bài hoặc đoạn tri thức có nội dung liên quan đến câu hỏi.

Hệ thống sử dụng mô hình AI do nhóm fine-tune để đánh giá mức độ liên quan giữa câu hỏi và những bài hoặc đoạn tri thức đã công bố.

Kết quả là danh sách Top-k bài hoặc đoạn liên quan, kèm giải thích khớp ý từ nội dung có thật, thông tin nguồn, phiên bản, mức độ phù hợp và đường dẫn mở đúng nội dung được phép truy cập.

Mô hình được lựa chọn là **Dual Encoder (Bi-Encoder) được fine-tune trên dữ liệu question–article/chunk relevance** *(một trong hai hướng được đặc tả gốc cho phép)*.

Chức năng này không thay thế tìm kiếm từ khóa tại `KNW-MF-03` và không bắt buộc sinh câu trả lời tự do như chatbot.

AI chỉ đưa ra đề xuất. Người dùng có quyền kiểm tra, chấp nhận hoặc từ chối đề xuất. Không có thao tác tự động thay đổi nội dung hoặc trạng thái công bố của bài tri thức.

#### 6.6.3. Luồng nghiệp vụ chính

1. Người dùng mở chức năng tìm kiếm tri thức tại `KNW-MF-03` và nhập câu hỏi bằng ngôn ngữ tự nhiên.

2. Người dùng gửi yêu cầu tìm kiếm AI.

3. Hệ thống kiểm tra quyền người dùng, xác định phạm vi dữ liệu được phép truy xuất và ghi nhận bản chụp đầu vào (*input snapshot*), bao gồm:
   - Câu hỏi.
   - Ngữ cảnh ngôn ngữ.
   - Phạm vi công ty, phòng ban và quyền truy cập.
   - Nguồn tri thức đã công bố và còn hiệu lực.
   - Phiên bản nguồn, taxonomy và thời điểm dữ liệu được xác định (*cutoff*).

4. Hệ thống kiểm tra tính hợp lệ của dữ liệu đầu vào, tạo yêu cầu dự đoán có mã định danh và khóa chống xử lý trùng (*idempotency key*).

5. Yêu cầu được đưa vào hàng đợi xử lý. Worker kiểm tra lại quyền và nguồn trước khi chạy mô hình.

6. Mô hình Dual Encoder đã fine-tune thực hiện:
   - Mã hóa câu hỏi thành vector biểu diễn.
   - Mã hóa hoặc truy xuất vector của những bài/đoạn tri thức hợp lệ.
   - Tính điểm tương đồng.
   - Xếp hạng và lựa chọn các bài/đoạn phù hợp nhất.

7. Hệ thống kiểm tra kết quả theo ngưỡng và quy tắc xác thực đã được phê duyệt. Nếu không đủ căn cứ, kết quả được đánh dấu `abstained` thay vì đưa ra gợi ý thiếu tin cậy.

8. Nếu có kết quả hợp lệ, hệ thống tạo danh sách Top-k gồm:
   - Bài hoặc đoạn tri thức liên quan.
   - Tiêu đề và đoạn nội dung phù hợp được phép hiển thị.
   - Mức độ phù hợp hoặc điểm xếp hạng.
   - Thông tin nguồn.
   - Phiên bản bài.
   - Đường dẫn đến đúng phiên bản được phép truy cập.
   - **Giải thích khớp ý:** nêu đoạn nội dung hoặc điều kiện nào trong nguồn làm căn cứ gợi ý và chỉ ra phần liên quan của câu hỏi. Giải thích không được bịa thông tin ngoài nguồn hoặc diễn giải điểm tương đồng thành xác suất đúng.

9. Hệ thống kiểm tra lại quyền, phiên bản và trạng thái hiệu lực trước khi trả kết quả cho người dùng.

10. Người dùng xem các gợi ý và lựa chọn chấp nhận hoặc từ chối. Khi mở bài, hệ thống tiếp tục áp dụng kiểm tra quyền của `KNW-MF-03`.

11. Hệ thống ghi nhận kết quả, quyết định người dùng và thông tin truy vết phục vụ đánh giá. Phản hồi chỉ được đưa vào dữ liệu huấn luyện của phiên bản tiếp theo sau khi được kiểm tra và gán nhãn phù hợp.

**Hậu điều kiện:**

- Yêu cầu có kết quả gợi ý hợp lệ, trạng thái từ chối gợi ý do thiếu căn cứ hoặc trạng thái lỗi rõ ràng.
- Kết quả không chứa dữ liệu ngoài phạm vi quyền của người dùng.
- Mỗi gợi ý có thông tin nguồn, phiên bản và model phục vụ truy vết.
- Không tự động chỉnh sửa hoặc công bố bài tri thức.

#### 6.6.4. Dữ liệu huấn luyện và gán nhãn

Theo `KNW-AI-01-RQ-01`, `KNW-AI-01-RQ-03` và chuẩn `DATA-01..04`, hệ thống phải có dữ liệu phù hợp để huấn luyện và đánh giá chức năng tìm kiếm ngữ nghĩa.

**Dữ liệu đầu vào**

Dữ liệu bao gồm:

- Câu hỏi hoặc ngữ cảnh tìm kiếm.
- Bài hoặc đoạn tri thức ứng viên.
- Chủ đề và thông tin phân loại liên quan.
- Phiên bản và trạng thái hiệu lực.
- Thông tin nguồn, phạm vi quyền và thời điểm dữ liệu.

**Nhãn mục tiêu**

Nhãn thể hiện mức độ liên quan giữa câu hỏi và bài/đoạn tri thức.

Các cặp dữ liệu phải được người có hiểu biết nghiệp vụ đánh giá. Tập dữ liệu phải có trường hợp tìm được nguồn phù hợp và trường hợp không có câu trả lời (*no-answer/no-match*).

Không được mặc định rằng người dùng không nhấp một kết quả thì kết quả đó không liên quan. Nhãn do model tạo ra nhưng chưa được người đánh giá xác nhận không được sử dụng làm ground truth độc lập.

**Quy mô tối thiểu**

| Thành phần | Yêu cầu tối thiểu |
| --- | --- |
| Câu hỏi/ngữ cảnh độc lập | 500 |
| Bài hoặc đoạn ứng viên | 2.000 |
| Cặp câu hỏi–bài/đoạn có nhãn | 5.000 |
| Câu hỏi/ngữ cảnh trong tập kiểm thử | 100 |
| Tỷ lệ hard negatives | Ít nhất 30% trong các mẫu âm |

Mẫu âm khó (*hard negative*) là những bài hoặc đoạn có vẻ liên quan về từ ngữ nhưng không thực sự phù hợp với yêu cầu của câu hỏi.

**Nguồn và chất lượng dữ liệu**

- Mỗi nguồn dữ liệu phải có thông tin xuất xứ, quyền sử dụng, phiên bản và checksum trong dataset manifest.
- Không được sử dụng tài liệu riêng tư hoặc dữ liệu cá nhân ngoài phạm vi được phép.
- Tối thiểu 20% mẫu kiểm tra có nhãn chủ quan phải được hai người gán nhãn độc lập; cần báo cáo mức độ đồng thuận và cách xử lý bất đồng.
- Phải có hướng dẫn gán nhãn và tập kiểm thử độc lập được xác nhận bởi người đánh giá.
- Dữ liệu tổng hợp chỉ được sử dụng bổ trợ phù hợp, không thay thế hoàn toàn dữ liệu kiểm thử thực tế hoặc benchmark hợp lệ.

**Chia tập dữ liệu và chống rò rỉ**

- Chia train/validation/test trước các bước tăng cường dữ liệu hoặc điều chỉnh đặc trưng.
- Tỷ lệ mặc định là 70% train, 15% validation và 15% test đối với dữ liệu độc lập.
- Các câu hỏi diễn đạt lại, phiên bản tài liệu hoặc dữ liệu cùng thực thể không được phân tán giữa các tập gây rò rỉ.
- Với dữ liệu phụ thuộc thời gian, áp dụng phương án chia theo thời gian và kiểm thử phù hợp.
- Không sử dụng tập test cuối để chọn checkpoint hoặc điều chỉnh ngưỡng.

**Điều kiện dữ liệu trước huấn luyện**

Nguồn dữ liệu, sơ đồ nhãn, tính hợp pháp, quy mô, phương án chia tập và độ khó phải được kiểm tra tại G0/G1.

Nếu không có dữ liệu hợp lệ đáp ứng mức sàn, chức năng được ghi nhận là **chưa đủ điều kiện huấn luyện**. Không tự dựng dữ liệu ngẫu nhiên hoặc hạ tiêu chí nghiệm thu để tiếp tục.

Mọi ngoại lệ về quy mô dữ liệu phải được phê duyệt bằng văn bản trước khi huấn luyện.

#### 6.6.5. Phương pháp mô hình và quy trình huấn luyện

**Phương pháp lựa chọn**

Hệ thống sử dụng Dual Encoder được fine-tune để học biểu diễn ngữ nghĩa của câu hỏi và bài/đoạn tri thức.

Mô hình phải có tham số được cập nhật thực sự trong quá trình huấn luyện. Việc chỉ tải mô hình embedding có sẵn và sử dụng nguyên trạng không được xem là đáp ứng yêu cầu AI tự xây dựng.

**Quy trình thực nghiệm**

1. Chuẩn bị dữ liệu và kiểm tra quyền sử dụng.
2. Làm sạch, xác định nhãn và chia tập dữ liệu.
3. Xây dựng pipeline mã hóa câu hỏi và bài/đoạn tri thức.
4. Fine-tune Dual Encoder với objective/loss phù hợp và hard negatives.
5. Đánh giá trên tập validation và lựa chọn checkpoint theo protocol đã khóa.
6. Chạy kiểm thử cuối trên tập test độc lập.
7. So sánh với các baseline và thực hiện ablation.
8. Lưu checkpoint, cấu hình, kết quả đánh giá và các artifact để có thể tái lập.

**Thông tin bắt buộc phải lưu**

- Backbone và phiên bản mô hình nền.
- Phần tham số được fine-tune và số tham số học.
- Objective/loss, cấu hình huấn luyện, seed và số bước/epoch.
- Phiên bản dữ liệu và phương pháp chia tập.
- Checkpoint hoặc adapter đã thay đổi.
- Checksum của model và artifact.
- Kết quả thực nghiệm và tài nguyên sử dụng.

**Baseline bắt buộc**

Mô hình phải được so sánh với ít nhất hai phương pháp:

1. `BM25` — tìm kiếm và xếp hạng theo từ khóa.
2. `Frozen Dense Retrieval` — tìm kiếm bằng mô hình biểu diễn ngữ nghĩa chưa fine-tune.

Các phương pháp phải được đánh giá trên cùng dữ liệu, candidate pool và điều kiện thí nghiệm phù hợp.

**Ablation bắt buộc**

Thực hiện ít nhất hai thí nghiệm nhằm xác định đóng góp của phương pháp học, ví dụ:

- Huấn luyện không sử dụng hard negatives.
- Đóng băng encoder hoặc loại bỏ phần fine-tune.

Không được chỉ thay đổi seed rồi xem đó là ablation.

#### 6.6.6. Kiểm soát quyền, phiên bản và độ tin cậy

**Kiểm soát quyền**

- Chỉ sử dụng bài/đoạn tri thức đã công bố, còn hiệu lực và thuộc phạm vi người yêu cầu được truy cập.
- Lọc quyền và hiệu lực trước khi retrieval/ranking, không chỉ loại kết quả ở giao diện.
- Kiểm tra quyền tại thời điểm tạo yêu cầu, khi worker xử lý và trước khi trả hoặc áp dụng kết quả.
- Không hiển thị tiêu đề, đoạn trích, điểm xếp hạng hoặc nguồn bị giới hạn.
- Không sử dụng liên kết nguồn để tự mở rộng quyền truy cập tài liệu.
- Phải kiểm tra quyền theo công ty, phòng ban và chủ sở hữu khi áp dụng.

**Kiểm soát phiên bản**

- Mỗi kết quả phải liên kết với đúng phiên bản bài được sử dụng để tính toán.
- Bài bị lưu trữ, bị thu hồi hoặc thay đổi quyền phải không còn được dùng làm nguồn gợi ý hiện hành.
- Nếu nguồn hoặc quyền thay đổi sau khi tạo yêu cầu, kết quả cũ phải được đánh dấu hết hiệu lực (`expired`) hoặc bị từ chối sử dụng.
- Cache và chỉ mục vector không được sử dụng để bỏ qua kiểm tra quyền và trạng thái hiệu lực tại máy chủ.
- Khi mở gợi ý, đường dẫn phải trỏ đúng phiên bản được phép truy cập.

**Xử lý không đủ căn cứ**

Nếu không có bài phù hợp hoặc điểm liên quan không đáp ứng ngưỡng đã phê duyệt, hệ thống phải trả trạng thái `abstained`, kèm lý do phù hợp.

Hệ thống không được tự suy diễn chính sách nghiệp vụ hoặc tạo nguồn tham khảo không tồn tại.

Điểm tương đồng của Dual Encoder không mặc nhiên là xác suất đúng. Việc công bố confidence phải có phương pháp hiệu chuẩn hoặc giải thích phù hợp.

#### 6.6.7. Vòng đời xử lý và tích hợp

Yêu cầu tìm kiếm AI sử dụng các trạng thái nghiệp vụ:

`requested → queued → running → proposed / abstained / failed → accepted / rejected / expired`

Trong đó:

- `requested`: Đã nhận yêu cầu.
- `queued`: Đang chờ xử lý.
- `running`: Model đang thực hiện suy luận.
- `proposed`: Có danh sách gợi ý hợp lệ để người dùng xem xét.
- `abstained`: Không đủ căn cứ để gợi ý.
- `failed`: Xử lý thất bại.
- `accepted`: Người dùng chấp nhận đề xuất và lựa chọn sử dụng kết quả.
- `rejected`: Người dùng từ chối đề xuất.
- `expired`: Kết quả không còn hợp lệ do nguồn, phiên bản hoặc quyền thay đổi.

Hệ thống phải lưu mã yêu cầu, người gửi, input snapshot, phiên bản model, nguồn, thời điểm, kết quả và quyết định người dùng.

Các yêu cầu trùng phải được xử lý bằng idempotency key và cơ chế kiểm soát đồng thời thích hợp.

**Tích hợp với MF-03**

`KNW-MF-06` trả kết quả gợi ý cho giao diện tìm kiếm tại `KNW-MF-03`.

Người dùng được phép mở bài hoặc đoạn tri thức theo phiên bản và quyền hiện tại.

Khi chức năng AI gặp lỗi, chức năng tìm kiếm thông thường của `KNW-MF-03` vẫn phải hoạt động.

#### 6.6.8. Nhánh thay thế và ngoại lệ

**TH-01 — Không có tri thức phù hợp**

Hệ thống trả trạng thái `abstained`, không đưa ra câu trả lời hoặc gợi ý không có căn cứ.

**TH-02 — Câu hỏi tiếng Việt không dấu hoặc nhiều ý**

Hệ thống xử lý câu hỏi theo khả năng model đã đánh giá. Nếu không đủ căn cứ hoặc không đáp ứng độ tin cậy, phải cảnh báo hoặc từ chối gợi ý.

**TH-03 — Hai phiên bản có nội dung mâu thuẫn**

Hệ thống chỉ xem phiên bản hiện hành hợp lệ là nguồn hướng dẫn; không sử dụng phiên bản lịch sử như nguồn hiện hành.

**TH-04 — Bài bị lưu trữ hoặc thu hồi**

Bài không được trả về như nguồn hướng dẫn hiện hành, kể cả khi vector của bài vẫn còn trong chỉ mục.

**TH-05 — Quyền truy cập thay đổi trong quá trình xử lý**

Yêu cầu bị dừng hoặc kết quả được đánh dấu `expired`. Không trả nội dung từ snapshot cũ cho người đã mất quyền.

**TH-06 — Model không khả dụng, timeout hoặc hết tài nguyên**

Hệ thống ghi trạng thái `failed`, cho phép xử lý lại theo chính sách retry chống trùng và không làm gián đoạn tìm kiếm thông thường.

**TH-07 — Người dùng từ chối kết quả**

Hệ thống ghi nhận quyết định và lý do nếu có. Không thay đổi bài tri thức hoặc các quyền liên quan.

**TH-08 — Xử lý trùng hoặc chấp nhận đồng thời**

Hệ thống chỉ ghi nhận một quyết định có hiệu lực cho cùng yêu cầu theo quy tắc đồng thời; các thao tác còn lại nhận trạng thái hoặc thông báo xung đột phù hợp.

**TH-09 — Nguồn tham khảo không còn truy cập được**

Hệ thống không tự động cấp quyền nguồn. Kết quả không còn hợp lệ phải bị loại hoặc đánh dấu hết hiệu lực.

**TH-10 — Chưa đủ dữ liệu để huấn luyện**

Chức năng không được tuyên bố sẵn sàng huấn luyện hoặc nghiệm thu. Nhóm phải xác nhận lại tính khả thi dữ liệu và xử lý tại G0 trước khi triển khai giai đoạn model.

#### 6.6.9. Yêu cầu đánh giá và nghiệm thu mô hình

**Chỉ số định lượng**

Theo nhóm chỉ số Ranking / Semantic Search của chuẩn AI chung:

| Chỉ số | Ngưỡng ban đầu |
| --- | --- |
| `NDCG@5` | ≥ 0,65 |
| `Recall@5` | ≥ 0,80 |
| `MRR` | Bắt buộc báo cáo |
| `No-match precision/recall` | Bắt buộc báo cáo |
| Cải thiện metric chính | Ít nhất 5 điểm phần trăm so với baseline mạnh nhất đã khóa, trừ trường hợp có tiêu chí thay thế được phê duyệt tại G0 |

Kết quả phải được đánh giá trên candidate pool đã xác định trước và phân biệt rõ kiểm thử trên toàn bộ kho với kiểm thử trên tập ứng viên lấy mẫu.

Ngưỡng trên là **yêu cầu đề bài**, không phải kết quả model đã đạt. Việc điều chỉnh chỉ được thực hiện theo protocol có lý do và được phê duyệt trước huấn luyện.

**Báo cáo đánh giá**

Hồ sơ nghiệm thu phải bao gồm:

- Kết quả metric tổng thể và theo các nhóm tình huống khó.
- Khoảng tin cậy 95% và phương án đánh giá độ biến động phù hợp.
- Các thí nghiệm với seed khác nhau khi có ngẫu nhiên.
- Kết quả so sánh hai baseline.
- Ít nhất hai ablation có giải thích.
- Báo cáo confidence/calibration hoặc coverage khi áp dụng.
- Phân tích ít nhất 20 lỗi thực của mô hình, có input, dự đoán, nhãn đúng và nguyên nhân giả thuyết.
- Tối thiểu 30 ca kiểm thử nghiệp vụ tích hợp.

**Các tình huống khó bắt buộc**

Bộ kiểm thử phải bao gồm:

- Bài bị thu hồi.
- Hai phiên bản nội dung mâu thuẫn.
- Câu hỏi tiếng Việt không dấu.
- Câu hỏi nhiều ý.
- Quyền truy cập vừa thay đổi.
- Trường hợp không có câu trả lời.
- Nguồn hoặc phiên bản thay đổi sau khi tạo yêu cầu.
- Lỗi model, timeout và retry.
- Người dùng từ chối kết quả.
- Ít nhất hai điều kiện khó xảy ra đồng thời.

#### 6.6.10. Yêu cầu vận hành nội bộ và bằng chứng bàn giao

Hệ thống phải sử dụng mô hình do nhóm huấn luyện hoặc fine-tune và triển khai trên hạ tầng nội bộ được quản lý.

- Không sử dụng API AI bên ngoài để thay thế bước huấn luyện, suy luận hoặc đánh giá bắt buộc.
- Tách biệt pipeline huấn luyện và dịch vụ suy luận.
- Quản lý phiên bản model, checkpoint, checksum và cấu hình.
- Xử lý hàng đợi có timeout, retry chống trùng và trạng thái lỗi.
- Kiểm thử khi model không khả dụng, worker khởi động lại hoặc hết tài nguyên.
- Đo thời gian chờ hàng đợi, thời gian suy luận và tài nguyên sử dụng; không tự đặt SLA cố định khi chưa xác nhận cấu hình triển khai.
- Có bằng chứng mạng nội bộ và kiểm soát truy cập để xác nhận không có cloud fallback.
- Có khả năng tái lập quy trình dữ liệu, huấn luyện, đánh giá và suy luận từ môi trường được mô tả.

Các tài liệu và artifact tối thiểu gồm:

- Dataset manifest, labeling guide và split IDs.
- `experiment_protocol.md`.
- `AI_MODEL_CARD.md`.
- Mã nguồn chuẩn bị dữ liệu, huấn luyện, suy luận và đánh giá.
- Checkpoint/adapter và checksum.
- Báo cáo baseline, ablation, metric, CI, các nhóm tình huống khó và lỗi model.
- API contract, test matrix và hướng dẫn vận hành.

#### 6.6.11. Tiêu chí chấp nhận

**`KNW-AC-06` — Tiêu chí chấp nhận gốc:**

Chức năng phải đáp ứng đầy đủ `KNW-AI-01-RQ-01..10`, các ngưỡng chất lượng Ranking / Semantic Search đã được xác nhận, các tình huống khó, yêu cầu dữ liệu, checkpoint học được, bằng chứng baseline/ablation và tối thiểu 30 ca tích hợp.

Không nghiệm thu chỉ dựa trên prompt, ảnh chụp màn hình hoặc kết quả được ghi cứng.

**Các trường hợp kiểm thử tiêu biểu:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF06-01` | Người dùng nhập câu hỏi có nguồn phù hợp | Trả về Top-k bài/đoạn, giải thích khớp ý, nguồn và phiên bản |
| `TC-MF06-02` | Câu hỏi không có nguồn đủ liên quan | Trả `abstained`, không bịa gợi ý |
| `TC-MF06-03` | Có bài Private của người khác liên quan đến câu hỏi | Không tiết lộ nội dung hoặc thông tin bị giới hạn |
| `TC-MF06-04` | Có hai phiên bản bài mâu thuẫn | Không dùng phiên bản cũ như hướng dẫn hiện hành |
| `TC-MF06-05` | Bài đã được lưu trữ | Không xuất hiện như nguồn hiện hành |
| `TC-MF06-06` | Người dùng bị thu hồi quyền sau khi gửi yêu cầu | Không được nhận hoặc áp dụng kết quả đã hết quyền |
| `TC-MF06-07` | Câu hỏi tiếng Việt không dấu | Được xử lý và đánh giá theo bộ kiểm thử đã xác định |
| `TC-MF06-08` | Câu hỏi có nhiều ý | Không bỏ qua kiểm tra mức độ liên quan và căn cứ |
| `TC-MF06-09` | Câu hỏi không dấu và quyền vừa thay đổi | Không làm lộ nguồn, xử lý đúng trạng thái kết quả |
| `TC-MF06-10` | Model không khả dụng | Ghi lỗi, không dùng cloud fallback; MF-03 vẫn hoạt động |
| `TC-MF06-11` | Cùng yêu cầu được gửi lặp | Không tạo tác động nghiệp vụ trùng |
| `TC-MF06-12` | Người dùng từ chối gợi ý | Lưu quyết định, không thay đổi bài gốc |
| `TC-MF06-13` | So sánh checkpoint fine-tune với BM25 và frozen dense | Có kết quả trên cùng bộ dữ liệu và candidate pool |
| `TC-MF06-14` | Chạy hai ablation | Có kết quả và phân tích đóng góp của thành phần học |
| `TC-MF06-15` | Đánh giá trên tập test độc lập | Có NDCG@5, Recall@5, MRR, no-match và báo cáo thống kê theo yêu cầu |
| `TC-MF06-16` | Chạy lại từ artifact được bàn giao | Tái lập được quy trình trên môi trường đã mô tả |

Bộ kiểm thử đầy đủ phải có tối thiểu 30 ca tích hợp, bao phủ cả luồng thành công và các tình huống lỗi, quyền, phiên bản và vận hành theo chuẩn `SYS-01..05`.

Việc hoàn thành phải được xác minh qua các cổng G0–G4 tương ứng với bài toán, dữ liệu, model, tích hợp và nghiệm thu.

### 6.7. KNW-MF-07 — Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết

#### 6.7.1. Thông tin nghiệp vụ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã luồng | `KNW-MF-07` |
| Tên luồng | Tạo đề xuất bài tri thức từ hồ sơ đã giải quyết |
| Yêu cầu chức năng | `KNW-FR-07` |
| Nhóm yêu cầu AI | `KNW-AI-02-RQ-01..10` |
| Tiêu chí chấp nhận | `KNW-AC-07` |
| Tác nhân chính | Người dùng có quyền truy cập hồ sơ nguồn |
| Tác nhân liên quan | Tác giả, Editor/Approver |
| Kích hoạt | Người dùng chủ động chọn hồ sơ đã giải quyết và yêu cầu tạo đề xuất |
| Tiền điều kiện vận hành AI | Hồ sơ nguồn hợp lệ; người yêu cầu có quyền; model đã được huấn luyện, đánh giá và triển khai nội bộ theo các cổng G0–G2 |

#### 6.7.2. Mô tả nghiệp vụ

Chức năng hỗ trợ chuyển kiến thức từ những hồ sơ nghiệp vụ đã giải quyết thành đề xuất bài tri thức có cấu trúc.

Người dùng chủ động chọn một hồ sơ đã đóng và yêu cầu AI tạo đề xuất. Hệ thống sử dụng mô hình sinh nội dung do nhóm fine-tune để tổng hợp các thông tin đã được xác nhận trong hồ sơ.

Đề xuất bài phải thể hiện được các phần:

- **Vấn đề:** Tình huống hoặc yêu cầu đã phát sinh.
- **Điều kiện:** Bối cảnh và điều kiện áp dụng.
- **Cách xử lý:** Các bước giải quyết đã được xác nhận.
- **Giới hạn:** Trường hợp không áp dụng, điểm chưa xác định hoặc cảnh báo cần lưu ý.

Mỗi thông tin thực tế trong đề xuất phải có căn cứ truy vết đến hồ sơ hoặc đoạn nguồn tương ứng.

AI chỉ tạo **đề xuất**, không tự động công bố bài tri thức.

Khi người dùng có quyền chấp nhận đề xuất, nội dung được chuyển thành bản nháp để biên tập theo `KNW-MF-01`. Nếu muốn chia sẻ trong phạm vi Department hoặc Company, bản nháp phải được duyệt theo `KNW-MF-02`.

#### 6.7.3. Luồng nghiệp vụ chính

1. Người dùng mở chức năng tạo đề xuất tri thức và chọn một hồ sơ đã giải quyết.

2. Hệ thống kiểm tra:
   - Quyền truy cập hồ sơ của người dùng.
   - Trạng thái hồ sơ đã đóng và có xác nhận kết quả xử lý.
   - Ghi chú xử lý và dữ liệu cần thiết.
   - Quyền sử dụng và công bố các nguồn liên quan.
   - Phiên bản nguồn và thời điểm chốt dữ liệu (*cutoff*).

3. Hệ thống kiểm tra cấu trúc và chất lượng dữ liệu. Nếu hợp lệ, hệ thống tạo bản chụp đầu vào (*input snapshot*), gồm nội dung cần xử lý, định danh nguồn, phiên bản, phạm vi quyền và thời điểm dữ liệu.

4. Hệ thống tạo yêu cầu xử lý AI có mã theo dõi, phiên bản model và khóa chống xử lý trùng (*idempotency key*), sau đó đưa vào hàng đợi.

5. Worker kiểm tra lại quyền và tính hợp lệ của nguồn trước khi chạy mô hình đã fine-tune.

6. Mô hình sinh đề xuất có cấu trúc từ nội dung hồ sơ. Hệ thống kiểm tra:
   - Mức độ đầy đủ của các phần bắt buộc.
   - Căn cứ nguồn cho từng thông tin thực tế.
   - Thông tin cá nhân hoặc dữ liệu cần che.
   - Nội dung thiếu căn cứ, mâu thuẫn hoặc chưa được xác nhận.

7. Nếu kết quả đáp ứng điều kiện đã phê duyệt, hệ thống tạo đề xuất gồm nội dung bài nháp, trích dẫn nguồn, báo cáo che dữ liệu (*redaction report*) và cảnh báo liên quan.

8. Hệ thống hiển thị nội dung hồ sơ được phép xem, đề xuất của AI, căn cứ nguồn và thông tin về mức độ chắc chắn hoặc giới hạn của kết quả.

9. Người dùng xem xét và lựa chọn:
   - Chấp nhận đề xuất để tiếp tục biên tập.
   - Từ chối đề xuất, có thể kèm lý do.

10. Khi người dùng chấp nhận, hệ thống kiểm tra lại quyền, phiên bản nguồn và các điều kiện an toàn. Chỉ người có quyền tạo bài mới được chuyển đề xuất thành bản nháp Knowledge.

11. Bản nháp được tạo theo `KNW-MF-01`, giữ liên kết với hồ sơ nguồn và các đoạn căn cứ. Tác giả tiếp tục chỉnh sửa, bổ sung và gửi duyệt theo `KNW-MF-02` khi cần công bố.

12. Hệ thống lưu kết quả xử lý, quyết định người dùng, phiên bản model, nguồn và thông tin truy vết.

**Hậu điều kiện:**

- Yêu cầu có trạng thái kết quả rõ ràng: đề xuất hợp lệ, không đủ căn cứ hoặc xử lý thất bại.
- Đề xuất được chấp nhận có thể trở thành bản nháp Knowledge sau khi kiểm tra quyền.
- Hồ sơ nghiệp vụ gốc không bị AI tự động sửa đổi.
- Không có bài tri thức nào được AI tự động công bố.

#### 6.7.4. Dữ liệu huấn luyện và gán nhãn

Theo `KNW-AI-02-RQ-01`, `KNW-AI-02-RQ-03` và chuẩn `DATA-01..04`, dữ liệu huấn luyện phải phản ánh đúng nhiệm vụ chuyển hồ sơ đã giải quyết thành bài tri thức có nguồn.

**Dữ liệu đầu vào**

Mỗi mẫu đầu vào gồm hồ sơ/ticket/case đã đóng, có xác nhận kết quả, ghi chú xử lý và các nguồn được phép sử dụng.

**Dữ liệu mục tiêu**

Dữ liệu mục tiêu là bài tri thức tương ứng đã được biên tập viên rà soát, gồm cấu trúc vấn đề, điều kiện, cách xử lý, giới hạn và các đoạn nguồn làm căn cứ (*source spans*).

Dữ liệu gán nhãn phải ghi nhận những thông tin cần che hoặc không được đưa vào nội dung công bố.

**Quy mô tối thiểu**

| Thành phần | Yêu cầu |
| --- | --- |
| Cặp hồ sơ–bài tri thức có nguồn đã được rà soát | Ít nhất 500 |
| Đầu vào kiểm thử độc lập | Ít nhất 100 |
| Tỷ lệ ca kiểm thử thiếu hoặc mâu thuẫn nguồn | Ít nhất 20% |
| Kiểm tra nhãn chủ quan | Ít nhất 20% mẫu kiểm tra có hai người gán nhãn độc lập |

Bộ dữ liệu phải có hướng dẫn gán nhãn, phương pháp xử lý bất đồng và tập kiểm thử được người đánh giá xác nhận.

**Nguồn, quyền và chống rò rỉ**

- Mỗi nguồn dữ liệu phải được ghi nhận trong dataset manifest, gồm xuất xứ, quyền sử dụng, schema, phiên bản, thời điểm thu thập và checksum.
- Không đưa thông tin cá nhân hoặc tài liệu khách hàng lên repository hay dịch vụ bên ngoài.
- Chia dữ liệu train/validation/test trước khi tăng cường dữ liệu hoặc điều chỉnh model.
- Các hồ sơ cùng case, thread, tài liệu gốc hoặc biến thể không được xuất hiện ở nhiều tập khác nhau gây rò rỉ.
- Tập test phải độc lập, không được dùng để chọn checkpoint hoặc điều chỉnh ngưỡng.
- Không dùng nội dung do model tự sinh nhưng chưa được người đánh giá xác nhận làm ground truth.

Nếu chưa có dữ liệu đáp ứng yêu cầu, chức năng được xác định là **chưa đủ điều kiện huấn luyện**. Việc thay đổi quy mô hoặc phương pháp nghiệm thu phải được phê duyệt trước khi huấn luyện; không tạo dữ liệu ngẫu nhiên chỉ để đạt số lượng.

#### 6.7.5. Mô hình và phương pháp thực nghiệm

Hệ thống sử dụng **mô hình sinh nội dung được fine-tune thực sự** trên dữ liệu hồ sơ–bài tri thức đã được rà soát.

Mô hình phải học cách tạo nội dung theo cấu trúc nghiệp vụ, đồng thời được kiểm tra bằng các bước xác minh căn cứ và che thông tin riêng tư.

Việc chỉ sử dụng model có sẵn với prompt hoặc mẫu văn bản cố định không đáp ứng yêu cầu tự xây dựng model.

**Quy trình thực nghiệm**

1. Chuẩn bị dữ liệu hợp lệ, nhãn và quy tắc che thông tin.
2. Chia dữ liệu chống rò rỉ và khóa tập kiểm thử.
3. Xác định backbone, objective/loss, cấu hình và ngân sách huấn luyện.
4. Fine-tune mô hình và lưu checkpoint/adapter có tham số thực sự thay đổi.
5. Đánh giá trên tập validation để lựa chọn checkpoint.
6. Đánh giá cuối trên tập test độc lập.
7. So sánh baseline và thực hiện ablation.
8. Lưu mã nguồn, cấu hình, seed, checksum, kết quả và bằng chứng tái lập.

**Baseline bắt buộc**

- `Extractive summary/template`: Tóm tắt hoặc tạo bài theo mẫu từ nội dung hồ sơ mà không sử dụng mô hình sinh đã fine-tune.
- `Frozen base model`: Mô hình nền chưa được fine-tune cho nhiệm vụ này.

Các phương pháp phải được so sánh công bằng trên cùng tập dữ liệu và điều kiện đánh giá.

**Ablation bắt buộc**

Thực hiện ít nhất hai ablation có lý do rõ ràng, chẳng hạn:

- Loại bỏ hoặc đóng băng thành phần được fine-tune.
- Loại bỏ một thành phần ngữ cảnh hoặc cơ chế hỗ trợ căn cứ nguồn để đánh giá ảnh hưởng.

Các ablation phải chứng minh được đóng góp của thành phần học, không chỉ thay đổi seed.

#### 6.7.6. Kiểm soát căn cứ nguồn, dữ liệu riêng tư và phân quyền

**Căn cứ nguồn**

- Mỗi thông tin thực tế trong bài đề xuất phải liên kết được tới đoạn hoặc bản ghi nguồn.
- Những bước xử lý đã thử nhưng thất bại không được trình bày thành giải pháp thành công.
- Dữ kiện chưa xác định phải được thể hiện là chưa xác định, không được tự suy đoán.
- Nguồn đã hết hiệu lực phải được nhận diện và không được dùng làm căn cứ hiện hành nếu không còn phù hợp.
- Khi thiếu hoặc mâu thuẫn nguồn, hệ thống phải cảnh báo hoặc trả trạng thái không đủ căn cứ (*abstained*).

**Bảo vệ dữ liệu**

- Hệ thống phải phát hiện, che hoặc loại bỏ thông tin không được phép đưa vào đề xuất, đồng thời lưu báo cáo xử lý.
- Việc che dữ liệu không được làm mất các thông tin cần thiết để kiểm tra căn cứ nguồn.
- Người dùng chỉ được xem nội dung hồ sơ và nguồn mà mình có quyền truy cập.
- Việc AI tạo đề xuất không tự động mở rộng quyền truy cập hồ sơ hoặc tệp nguồn.
- Kết quả dự đoán, dữ liệu cache và bản chụp đầu vào phải tuân thủ cùng giới hạn bảo mật với nguồn.

**Kiểm soát phiên bản**

- Yêu cầu AI phải ghi nhận phiên bản hồ sơ và nguồn tại thời điểm tạo.
- Trước khi chạy và trước khi áp dụng đề xuất, hệ thống phải kiểm tra lại quyền và phiên bản.
- Nếu nguồn thay đổi hoặc quyền bị thu hồi, kết quả cũ phải được đánh dấu hết hiệu lực (*expired*) hoặc bị từ chối áp dụng.
- Khi chấp nhận đề xuất, hệ thống không được ghi đè hồ sơ gốc hoặc một bản nháp đã bị người khác chỉnh sửa.

**Phê duyệt của con người**

- Người dùng có quyền xem đề xuất không mặc nhiên có quyền tạo hoặc công bố bài Knowledge.
- Người có quyền tạo bài phải xác nhận trước khi áp dụng đề xuất thành bản nháp.
- Bản nháp được biên tập và kiểm tra nguồn theo `KNW-MF-01`.
- Việc công bố Department hoặc Company phải tuân thủ `KNW-MF-02`.
- AI không được tự quyết định duyệt bài, miễn yêu cầu căn cứ nguồn hoặc mở rộng phạm vi chia sẻ.

#### 6.7.7. Vòng đời yêu cầu AI và xử lý ngoại lệ

Yêu cầu AI sử dụng các trạng thái:

`requested → queued → running → proposed / abstained / failed → accepted / rejected / expired`

Trong đó:

- `requested`: Đã tiếp nhận yêu cầu.
- `queued`: Đang chờ worker xử lý.
- `running`: Đang thực hiện suy luận.
- `proposed`: Đã tạo đề xuất hợp lệ.
- `abstained`: Không đủ căn cứ để tạo đề xuất.
- `failed`: Xử lý thất bại.
- `accepted`: Đề xuất được người có thẩm quyền chấp nhận.
- `rejected`: Người dùng từ chối đề xuất.
- `expired`: Đề xuất không còn hợp lệ do thay đổi nguồn, phiên bản hoặc quyền.

**Các trường hợp ngoại lệ**

| Mã | Tình huống | Cách xử lý |
| --- | --- | --- |
| `TH-01` | Hồ sơ chưa đóng hoặc chưa xác nhận xử lý | Không tạo đề xuất; thông báo điều kiện chưa đạt |
| `TH-02` | Thiếu ghi chú hoặc căn cứ nguồn | Cảnh báo hoặc `abstained`; không tự dựng bước xử lý |
| `TH-03` | Hồ sơ chứa thông tin cá nhân | Áp dụng kiểm tra, che dữ liệu và yêu cầu rà soát trước khi sử dụng |
| `TH-04` | Hồ sơ ghi nhận giải pháp thử thất bại | Phân biệt bước thất bại với cách xử lý được xác nhận |
| `TH-05` | Nhiều khách hàng cùng xuất hiện trong thread | Không trộn dữ liệu hoặc làm lộ thông tin của người khác |
| `TH-06` | Nguồn mâu thuẫn hoặc nguyên nhân chưa xác định | Cảnh báo, thể hiện phần chưa chắc chắn hoặc `abstained` |
| `TH-07` | Nguồn hoặc quyền thay đổi sau khi tạo yêu cầu | Dừng xử lý hoặc đánh dấu kết quả `expired` |
| `TH-08` | Model lỗi, timeout hoặc hết tài nguyên | Ghi `failed`, cho phép retry chống trùng; không ảnh hưởng hồ sơ gốc |
| `TH-09` | Người dùng không có quyền tạo bài | Không cho chuyển đề xuất thành bản nháp |
| `TH-10` | Hai thao tác cùng chấp nhận một đề xuất | Chỉ một lần áp dụng thành công; thao tác còn lại nhận trạng thái hoặc thông báo xung đột |
| `TH-11` | Người dùng từ chối đề xuất | Lưu quyết định và lý do nếu có; không tạo bài |
| `TH-12` | Không có dữ liệu huấn luyện đạt yêu cầu | Không tuyên bố model đã đủ điều kiện huấn luyện hoặc nghiệm thu |

Các trường hợp khó phải có dữ liệu và kết quả mong đợi cụ thể, bao gồm ít nhất hai tình huống kết hợp nhiều điều kiện khó.

#### 6.7.8. Yêu cầu chất lượng và nghiệm thu mô hình

Theo nhóm chỉ số **Grounded generation** trong chuẩn AI chung, mô hình phải đáp ứng các ngưỡng ban đầu sau:

| Chỉ số | Yêu cầu |
| --- | --- |
| Factual claims có căn cứ nguồn | Ít nhất 95% các thông tin thực tế trong output được chấp nhận có nguồn hỗ trợ |
| Xử lý trường hợp thiếu nguồn | Ít nhất 90% trường hợp thiếu nguồn được từ chối hoặc cảnh báo đúng |
| Độ đầy đủ của output | Ít nhất 80% đầu vào có thể trả lời phải tạo được output đủ ý theo rubric |
| So sánh baseline | Báo cáo chất lượng so với baseline mạnh nhất đã khóa |
| Ablation | Ít nhất 2 |
| Phân tích lỗi model | Ít nhất 20 lỗi thực |
| Ca kiểm thử nghiệp vụ tích hợp | Ít nhất 30 |

Không được đạt ngưỡng bằng cách từ chối mọi đầu vào.

**Yêu cầu báo cáo**

- Chất lượng căn cứ nguồn và độ đầy đủ nội dung theo rubric đã khóa.
- Kết quả tổng thể và theo các nhóm tình huống khó.
- Tỷ lệ đề xuất bị chặn, cảnh báo hoặc từ chối.
- Kết quả baseline và ablation.
- Khoảng tin cậy 95% và độ biến động thực nghiệm phù hợp.
- Phân tích ít nhất 20 lỗi, gồm đầu vào, dự đoán, kết quả đúng và nguyên nhân giả thuyết.
- Khả năng tái lập kết quả từ dữ liệu và checkpoint được bàn giao.

Các ngưỡng trên là yêu cầu đề bài, không phải kết quả đã đạt. Việc thay đổi phải được phê duyệt theo protocol trước khi huấn luyện.

#### 6.7.9. Vận hành và tích hợp nội bộ

- Huấn luyện, suy luận và đánh giá bằng mô hình do nhóm vận hành trên hạ tầng nội bộ.
- Không sử dụng API AI bên ngoài hoặc cloud fallback để thay thế phần mô hình bắt buộc.
- Tách biệt quy trình huấn luyện và dịch vụ suy luận.
- Quản lý model version, checkpoint, tokenizer/schema version và checksum.
- Job phải có mã theo dõi, timeout, retry chống trùng và trạng thái lỗi.
- Kiểm tra quyền tại thời điểm tạo yêu cầu, khi worker chạy và trước khi áp dụng kết quả.
- Kiểm thử khi model không hoạt động, worker khởi động lại hoặc gặp lỗi tài nguyên.
- Ghi nhận thời gian hàng đợi, thời gian suy luận và tài nguyên sử dụng trên cấu hình triển khai đã xác định.
- Không để lỗi AI làm gián đoạn chức năng quản lý hồ sơ hoặc biên soạn Knowledge thông thường.

**Nguồn hồ sơ nghiệp vụ**

Việc tích hợp với hệ thống quản lý ticket/case phải sử dụng model hoặc nguồn hồ sơ thực tế đã được xác minh trong môi trường triển khai.

Không mặc định rằng ứng dụng Helpdesk hoặc các model của phiên bản Enterprise đã tồn tại trong Odoo 19 Community.

Nếu nguồn hồ sơ chưa được xác nhận, nhóm phải ghi nhận phụ thuộc tích hợp và chưa được tuyên bố đã hoàn thành luồng end-to-end bằng dữ liệu giả lập.

Đầu vào của chức năng này là hồ sơ thuộc model `erp.knowledge.source.case` (mục 4.7). Kết nối tới nguồn Helpdesk thật vẫn phải được xác minh; không được dùng dữ liệu giả lập để xác nhận luồng end-to-end (mục 2.4).

#### 6.7.10. Tiêu chí chấp nhận

**`KNW-AC-07` — Tiêu chí chấp nhận gốc:**

Chức năng phải đáp ứng `KNW-AI-02-RQ-01..10`, các ngưỡng Grounded generation đã được xác nhận, các tình huống khó, yêu cầu dữ liệu và huấn luyện, checkpoint học được, baseline/ablation và tối thiểu 30 ca tích hợp.

Không nghiệm thu bằng prompt, ảnh chụp màn hình hoặc output ghi cứng.

**Các trường hợp kiểm thử tiêu biểu:**

| Mã kiểm thử | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| `TC-MF07-01` | Người có quyền chọn hồ sơ đã giải quyết hợp lệ | Tạo được yêu cầu AI với snapshot và phiên bản nguồn |
| `TC-MF07-02` | Hồ sơ chưa đóng hoặc chưa xác nhận | Không cho tạo đề xuất từ hồ sơ không hợp lệ |
| `TC-MF07-03` | Hồ sơ có đủ căn cứ | Sinh đề xuất có cấu trúc và source spans |
| `TC-MF07-04` | Hồ sơ thiếu căn cứ quan trọng | Cảnh báo hoặc `abstained`, không bịa bước xử lý |
| `TC-MF07-05` | Hồ sơ có thông tin cá nhân | Thông tin cần bảo vệ được xử lý và ghi nhận trong redaction report |
| `TC-MF07-06` | Hồ sơ có bước xử lý từng thất bại | Không trình bày bước thất bại như giải pháp thành công |
| `TC-MF07-07` | Nhiều khách hàng trong cùng thread | Không trộn hoặc làm lộ dữ liệu giữa khách hàng |
| `TC-MF07-08` | Nguồn mâu thuẫn, nguyên nhân chưa xác định | Thể hiện cảnh báo hoặc từ chối đề xuất phù hợp |
| `TC-MF07-09` | Người dùng mất quyền sau khi gửi yêu cầu | Không được xem hoặc áp dụng kết quả từ quyền cũ |
| `TC-MF07-10` | Nguồn đổi phiên bản | Kết quả cũ hết hiệu lực, không áp dụng vào dữ liệu mới |
| `TC-MF07-11` | Model down, timeout hoặc OOM | Ghi lỗi có truy vết; hồ sơ gốc vẫn hoạt động |
| `TC-MF07-12` | Retry hoặc chấp nhận đồng thời | Không tạo bản nháp trùng hoặc ghi đè trái phép |
| `TC-MF07-13` | Người dùng từ chối đề xuất | Lưu quyết định, không tạo bài |
| `TC-MF07-14` | Người có quyền chấp nhận đề xuất | Tạo bản nháp theo MF-01, giữ nguồn và không tự công bố |
| `TC-MF07-15` | Bản nháp AI được gửi công bố cho Department hoặc Company | Phải trải qua MF-02 |
| `TC-MF07-16` | Đánh giá checkpoint fine-tune | Có bằng chứng tham số học thay đổi và kết quả trên tập test độc lập |
| `TC-MF07-17` | Chạy hai baseline và hai ablation | Có kết quả so sánh công bằng và phân tích |
| `TC-MF07-18` | Đánh giá căn cứ nguồn, thiếu nguồn và độ đầy đủ | Có kết quả đáp ứng ngưỡng Grounded generation và báo cáo theo rubric |

Bộ kiểm thử tích hợp đầy đủ phải có ít nhất 30 ca, bao phủ luồng thành công, dữ liệu thiếu, bảo mật, quyền, phiên bản, lỗi model, xử lý đồng thời và phản hồi người dùng.

Hồ sơ bàn giao phải có dataset manifest, hướng dẫn gán nhãn, split IDs, experiment protocol, mã nguồn huấn luyện/suy luận/đánh giá, checkpoint, báo cáo metric, baseline, ablation, phân tích lỗi, test matrix và hướng dẫn chạy nội bộ.

Chức năng chỉ được nghiệm thu sau khi đáp ứng các cổng G0–G4 và có bằng chứng chạy lại được trong môi trường đã mô tả.

---

## 7. Yêu cầu phi chức năng và nguyên tắc tích hợp

### 7.1. Bảo mật

Hệ thống phải kiểm soát truy cập ở phía máy chủ, bao gồm thao tác qua giao diện, URL trực tiếp, RPC, tệp đính kèm, xuất dữ liệu và tác vụ nền.

Khi triển khai, các kết nối phải sử dụng cơ chế bảo vệ phù hợp như HTTPS/TLS. Mật khẩu, token và khóa tích hợp không được đưa vào giao diện hoặc bản xuất dữ liệu.

### 7.2. Tính nhất quán và toàn vẹn dữ liệu

Các thao tác nghiệp vụ phải tuân thủ transaction của Odoo và kiểm tra điều kiện phiên bản khi chuyển trạng thái.

Việc gửi lại cùng một yêu cầu không được tạo ra các hiệu ứng nghiệp vụ trùng lặp.

### 7.3. Tác vụ nền

Các tác vụ xử lý dài, bao gồm xử lý AI, phải có cơ chế theo dõi trạng thái phù hợp.

Trạng thái tác vụ cần phân biệt tối thiểu: chờ xử lý, đang chạy, hoàn tất và thất bại.

### 7.4. Truy vết

Các thao tác ảnh hưởng đến trạng thái, phiên bản, quyền hoặc kết quả nghiệp vụ phải duy trì thông tin đủ để phục vụ kiểm tra và đối chiếu.

Đối với các hành động nhạy cảm, thông tin truy vết cần bao gồm người thực hiện, thời điểm, trạng thái trước và sau cùng lý do thay đổi.

### 7.5. Tích hợp liên phân hệ

Trao đổi dữ liệu giữa các phân hệ phải duy trì mã hồ sơ nguồn, mã yêu cầu hoặc sự kiện và phiên bản dữ liệu liên quan.

Hệ thống tiếp nhận phải xử lý trường hợp gửi trùng. Kết quả chưa được hệ thống phụ thuộc xác nhận không được tự động xem là thành công.

Khi phân hệ phụ thuộc bị tắt hoặc xảy ra lỗi, hệ thống phải cung cấp thông tin trạng thái và lý do để có thể xử lý hoặc đối soát.

### 7.6. Khả năng sử dụng và kiểm thử

Giao diện phải hiển thị rõ trạng thái bài, phiên bản, phạm vi quyền và thông báo lỗi có thể hành động.

Kiểm thử phải bao phủ các tình huống phân quyền xuyên bài viết, tệp đính kèm, truy xuất AI, nội dung định dạng không an toàn và điều hướng tới phiên bản lịch sử.

Giao diện hiển thị đơn vị, múi giờ, điều kiện lọc và trạng thái rõ ràng. Thông báo lỗi chỉ ra hành động tiếp theo mà người dùng có thể thực hiện (`Knowledge/REQUIREMENTS.md` mục 8).

### 7.7. Hiệu năng

- Mục tiêu tham khảo: ít nhất 90% API thông thường hoàn tất trong 5 giây với 100 người dùng đồng thời, trên cấu hình Odoo, cơ sở dữ liệu và bộ dữ liệu được chốt. Đây là mục tiêu tham khảo, không phải kết quả đã đo hay SLA cam kết.
- Xử lý AI không áp ngưỡng 5 giây. Ngân sách thời gian được chốt sau khi có cấu hình triển khai (mục 2.6). Hệ thống đo riêng thời gian chờ hàng đợi và thời gian suy luận (`SYS-04`).
- Nhập hoặc xuất hàng loạt, tạo báo cáo và xử lý AI vượt thời gian phản hồi thông thường phải chạy nền; người dùng theo dõi được mã tác vụ và trạng thái (mục 7.3).

### 7.8. Chạy AI nội bộ (`LOCAL-01..03`)

- Huấn luyện, suy luận, embedding, đánh giá và mọi thành phần model của hai chức năng AI do nhóm vận hành trên hạ tầng nội bộ được xác định. Cấm API bên ngoài, proxy tới vendor, cloud fallback, remote model judge, telemetry gửi nội dung và tìm kiếm web trong luồng AI (`LOCAL-01`).
- Địa chỉ dịch vụ AI nội bộ nằm trong danh sách cho phép (allowlist), kiểm tra cả URL và chuyển hướng; môi trường chạy chặn truy cập Internet ra ngoài trong khi vẫn cho phép luồng nội bộ đã khai báo (`LOCAL-02`).
- Bằng chứng nghiệm thu gồm: chạy toàn bộ luồng khi Internet bị chặn; thử endpoint ngoài và chuyển hướng ra ngoài đều bị chặn; nhánh timeout và retry không phát sinh cloud fallback; nộp cấu hình mạng, danh sách endpoint, kiểm tra phụ thuộc và nhật ký chặn; nhật ký không chứa nội dung tài liệu hoặc bí mật ngoài phạm vi (`LOCAL-03`).
- Bộ kiểm thử không chỉ dùng HTTP giả lập; cần bằng chứng mạng thực.

### 7.9. Nền tảng Odoo và kiểm thử cài đặt

- Add-on được kiểm thử cài mới và nâng cấp trên cơ sở dữ liệu kiểm thử riêng (`Odoo/CUSTOMIZATION_GUIDE.md` mục 7).
- Kiểm thử quyền chạy bằng người dùng thường đúng nhóm, hai người dùng cùng nhóm, người dùng thuộc hai công ty và người dùng vừa bị thu hồi quyền. Không dùng `sudo()` để làm kiểm thử vượt qua.
- Không gỡ cài đặt add-on để rollback hoặc ẩn chức năng.
- Mọi thao tác dùng transaction của Odoo. Không tự `commit` giữa các bước của một thao tác nghiệp vụ.

---

## 8. Ma trận truy vết yêu cầu

### 8.1. Truy vết yêu cầu chức năng

| Yêu cầu chức năng | Luồng nghiệp vụ | Hợp đồng yêu cầu | Tiêu chí chấp nhận |
| --- | --- | --- | --- |
| `KNW-FR-01` | `KNW-MF-01` | `KNW-RQ-CORE-01` | `KNW-AC-01` |
| `KNW-FR-02` | `KNW-MF-02` | `KNW-RQ-CORE-02` | `KNW-AC-02` |
| `KNW-FR-03` | `KNW-MF-03` | `KNW-RQ-CORE-03` | `KNW-AC-03` |
| `KNW-FR-04` | `KNW-MF-04` | `KNW-RQ-CORE-04` | `KNW-AC-04` |
| `KNW-FR-05` | `KNW-MF-05` | `KNW-RQ-CORE-05` | `KNW-AC-05` |
| `KNW-FR-06` | `KNW-MF-06` | `KNW-AI-01-RQ-01..10` | `KNW-AC-06` |
| `KNW-FR-07` | `KNW-MF-07` | `KNW-AI-02-RQ-01..10` | `KNW-AC-07` |

Các hợp đồng nghiệp vụ và tiêu chí chấp nhận phải được duy trì nhất quán trong đặc tả chi tiết và bộ kiểm thử của từng luồng.

### 8.2. Truy vết hợp đồng nghiệp vụ nền `KNW-RQ-CORE-01..05`

| Hợp đồng | Nội dung ràng buộc chính (theo `Knowledge/REQUIREMENTS.md` mục 12) | Luồng | Mục đặc tả trong tài liệu này | Kiểm thử |
| --- | --- | --- | --- | --- |
| `KNW-RQ-CORE-01` | Cây bài, tiêu đề và nội dung, nguồn liên kết, bản nháp. Cấm vòng lặp; sanitize rich text; bản nháp không lộ cho người chỉ đọc bài công bố. | `KNW-MF-01` | 6.1.4 đến 6.1.7; 4.6 | 6.1.8 (`KNW-AC-01`) |
| `KNW-RQ-CORE-02` | Người duyệt, bản chụp nháp, phạm vi công bố, chính sách duyệt. Phát hiện xung đột phiên bản; không công bố bản chưa duyệt. | `KNW-MF-02` | 6.2.2 đến 6.2.8 | `TC-MF02-01..12` |
| `KNW-RQ-CORE-03` | Truy vấn, bài công bố, ngôn ngữ, phiên bản, ACL. Lọc quyền và hiệu lực trước khi truy xuất và xếp hạng; bài riêng tư không lộ qua đoạn trích, điểm hay gợi ý. | `KNW-MF-03` | 6.3.3 đến 6.3.7 | `TC-MF03-01..12` |
| `KNW-RQ-CORE-04` | Lịch sử phiên bản, đối chiếu nội dung, khôi phục. Khôi phục tạo revision mới, không hồi sinh quyền đã thu hồi. | `KNW-MF-04` | 6.4.3 đến 6.4.6 | `TC-MF04-01..12` |
| `KNW-RQ-CORE-05` | Liên kết bài, phân loại, lưu trữ, tham chiếu ngược. Bài lưu trữ có trạng thái rõ ở mọi nơi tham chiếu; liên kết tới bài lưu trữ hoặc mất quyền hiển thị không khả dụng. | `KNW-MF-05` | 6.5.4 đến 6.5.6 | `TC-MF05-01..13` |

### 8.3. Truy vết hai chức năng AI

| Yêu cầu AI | Nội dung | `KNW-AI-01` (`KNW-MF-06`) | `KNW-AI-02` (`KNW-MF-07`) |
| --- | --- | --- | --- |
| `RQ-01` | Dữ liệu và nhãn | 6.6.4 | 6.7.4 |
| `RQ-02` | Mô hình phải tự học | 6.6.5 | 6.7.5 |
| `RQ-03` | Quy mô và chia tập dữ liệu | 6.6.4 | 6.7.4 |
| `RQ-04` | Đầu ra và giải thích | 6.6.3 (bước 8); 6.6.6 | 6.7.3 (bước 7); 6.7.6 |
| `RQ-05` | Các tình huống khó bắt buộc | 6.6.9 | 6.7.7 |
| `RQ-06` | So sánh công bằng: baseline và ablation | 6.6.5 | 6.7.5 |
| `RQ-07` | Chất lượng định lượng | 6.6.9 | 6.7.8 |
| `RQ-08` | Gắn vào nghiệp vụ | 6.6.7 | 6.7.2; 6.7.6 |
| `RQ-09` | Chạy nội bộ và vận hành | 6.6.10 | 6.7.9 |
| `RQ-10` | Bằng chứng nghiệm thu | 6.6.11 (`TC-MF06-01..16`) | 6.7.10 (`TC-MF07-01..18`) |

### 8.4. Truy vết yêu cầu phi chức năng và yêu cầu chung của chuẩn AI

| Mã | Nội dung | Nơi áp dụng trong tài liệu này |
| --- | --- | --- |
| `DATA-01..04` | Nguồn và quyền dữ liệu, nhãn và thời điểm, chống rò rỉ, quy mô sàn và ca khó | 6.6.4; 6.7.4; mục 2.6 |
| `EXP-01..04` | Khóa thiết kế thực nghiệm, baseline công bằng, ablation, báo cáo đánh giá | 6.6.5; 6.6.9; 6.7.5; 6.7.8 |
| `SYS-01` | Vòng đời dự đoán | 6.6.7; 6.7.7; 7.3 |
| `SYS-02` | Quyền và đồng thời | 3.4; 6.6.6; 6.7.6; 7.2 |
| `SYS-03` | Giải thích và người duyệt | 6.6.3 (bước 8 và 10); 6.7.3 (bước 9); 6.7.6 |
| `SYS-04` | Vận hành thực | 6.6.10; 6.7.9; 7.7 |
| `SYS-05` | Bộ tình huống tích hợp tối thiểu 30 ca mỗi chức năng | 6.6.9; 6.6.11; 6.7.8; 6.7.10 |
| `LOCAL-01` | Ranh giới chạy nội bộ | 2.3; 6.6.10; 6.7.9; 7.8 |
| `LOCAL-02` | Thực thi kỹ thuật: allowlist, chặn Internet ra ngoài | 4.6; 7.8 |
| `LOCAL-03` | Bằng chứng nghiệm thu chạy nội bộ | 7.8 |
| Bảo mật, toàn vẹn, truy vết, tác vụ nền, khả năng sử dụng | Phi chức năng của phân hệ (`Knowledge/REQUIREMENTS.md` mục 8) | 7.1 đến 7.9 |
| `G0`–`G4` | Các cổng kiểm soát | 6.6.11; 6.7.10; 2.5; 2.6 |
