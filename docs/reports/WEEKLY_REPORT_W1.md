# WEEKLY REPORT — TUẦN 1 (SPRINT 1 / GATE G0)

## 1. Thông tin chung

| Hạng mục                        | Nội dung                                                                                                                                                                                                          |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nhóm thực hiện**              | Nhóm B — Môn Công nghệ Phần mềm (UTH)                                                                                                                                                                             |
| **Đề tài / Phân hệ**            | **Knowledge (Kho tri thức nội bộ)** — Add-on `custom_addons/erp_knowledge_student`                                                                                                                                |
| **Nền tảng kỹ thuật**           | Odoo 19.0 Community + PostgreSQL 15 (Docker Compose) · 2 Model AI nội bộ (`LOCAL-01..03`)                                                                                                                         |
| **Kỳ báo cáo**                  | Tuần 1: **16/12/2026 – 22/12/2026** (`OD Sprint 1`: 17/12 – 22/12/2026)                                                                                                                                           |
| **Mục tiêu tuần (Sprint Goal)** | Hoàn tất **Cổng đánh giá Gate G0**: chốt đặc tả nghiệp vụ/phân quyền, thiết kế ERD/SWD, dựng Docker Odoo 19 + Postgres 15, tạo khung add-on cài/nâng cấp sạch và khóa `experiment_protocol.md` cho 2 bài toán AI. |
| **Quản lý dự án**               | Jira Space `Odoo19` (`OD`) · GitHub [`CNPM-Nhom-B-UTH`](https://github.com/nguyenhuy1232006-collab/CNPM-Nhom-B-UTH)                                                                                               |
| **Trạng thái Sprint 1**         | **COMPLETED — Hoàn thành 6/6 task (`23/23` Story Points — 100%) đúng hạn 21/12/2026**                                                                                                                             |
| **Người tổng hợp**              | Nguyễn Hữu Huy (Tech Lead / Git & Jira Integrator)                                                                                                                                                                |

---

## 2. Mục đích & Kết quả đạt được trong Sprint 1 (Gate G0)

### 2.1. Mục đích của Tuần 1

Trước khi lập trình nghiệp vụ và huấn luyện mô hình AI, Nhóm B tập trung hoàn tất toàn bộ điều kiện bắt buộc của **Gate G0** (`AI_REQUIREMENTS_STANDARD.md` mục 8 & `Knowledge/REQUIREMENTS.md` mục 11):

1. **Thiết lập chuẩn làm việc nhóm:** Áp dụng quy trình Jira Scrum ↔ GitHub (`Fork → Branch → Conventional Commit [OD-xx] → Pull Request → Leader Review & Merge`), bật Branch Protection cấm push thẳng lên `main`.
2. **Chốt bài toán & phạm vi kỹ thuật:** Do app `knowledge` (cũng như `documents`, `helpdesk`, `ai`) không có trong kho Odoo 19.0 Community public, nhóm chốt tự xây mới bộ model `erp.knowledge.*` trên `depends: ['base', 'mail']`, chốt tuyến duyệt **1 cấp** (tác giả không tự duyệt) và bổ sung model nguồn `erp.knowledge.source.case` phục vụ end-to-end cho `KNW-AI-02`.
3. **Chuẩn bị sẵn hạ tầng tái lập được:** Đảm bảo cả 6 thành viên có chung 1 môi trường Docker Compose (Odoo 19.0 + PostgreSQL 15) và bộ khung add-on đã kiểm chứng cài mới/nâng cấp pass test.
4. **Khóa thiết kế thực nghiệm AI trước khi thu thập/train:** Tránh rủi ro thiếu dữ liệu, sai phần cứng hoặc sai tiêu chí đánh giá ở các cổng G1–G2.

### 2.2. Chỉ số hoàn thành thực tế trên GitHub & Jira

- **Jira (`OD Sprint 1`):** `6/6` task `Done` (`23/23` Story Points — đã bấm **Complete sprint**).
- **GitHub (`main`):** **26 commits**, **5 Pull Requests đã được review & merge** (`#3`, `#6`, `#1`, `#7`, `#2`), **2 PR cũ đã đóng sạch** (`#4`, `#5`), **25 file sạch** (không dính `.env`, mật khẩu thật, file rác hệ điều hành hay trọng số lớn).
- **Đóng góp thành viên:** **6/6 thành viên** đều có commit, PR và Task Report hợp lệ trên nhánh `main`.

### 2.3. Chi tiết kết quả & Đánh giá Effort từng thành viên

| Mã Jira     | Thành viên (GitHub)                            | Điểm | PR / Commits trên `main`                                                                        | Sản phẩm bàn giao (Deliverables)                                                                                                                                                                                            |  Effort  | Nhận xét đánh giá                                                                                                     |
| ----------- | ---------------------------------------------- | :--: | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------: | --------------------------------------------------------------------------------------------------------------------- |
| **`OD-12`** | **Trần Mỹ Tâm** (`tamtm835912-sudo`)           |  5   | **PR #1** (4 commits: `14b948f` → `2a1c4f0` · Merged 20/12)                                     | `docs/experiment_protocol.md` (225 dòng: chốt máy `CPU 8 luồng, RAM 16 GB, CPU-only`, 2 backbone `e5-small` & `Qwen2.5-1.5B`, 2 baselines, 2 ablations, 3 seeds, `LOCAL-01..03`) và `docs/LABELING_GUIDE.md` (54 dòng).     | **130%** | Xuất sắc nhất tuần: nộp PR rất sớm, sửa trọn 5 điểm review ngay tối 19/12 và được duyệt ngày 20/12 (trước hạn 21/12). |
| **`OD-7`**  | **Nguyễn Hữu Huy** (`nguyenhuy1232006-collab`) |  2   | Root commit `d7d2906` + 5 merge commits (`b69eb88`, `babe896`, `51bda18`, `915adf0`, `560a532`) | `README.md`, `.gitignore`, `.github/PULL_REQUEST_TEMPLATE.md`, thiết lập Jira Space `Odoo19`, nối GitHub App, bật Branch Protection `main`, điều phối nhóm, review sâu & merge 100% PR.                                     | **120%** | Hoàn thành hạ tầng sớm ngay 16/12, kiểm soát chất lượng kỹ thuật & tiến độ toàn Sprint 1.                             |
| **`OD-8`**  | **Kim Yến** (`kyen-p`)                         |  5   | **PR #3** (2 commits: `a3ed546`, `c44c027` · Merged 19/12)                                      | `docs/SRS.md` (~148 KB, phủ đủ 7 MF, 5 RQ-CORE, 2 AI, 7 AC, chốt G0) và `docs/ROLE_MATRIX.md` (~33 KB, 4 nhóm quyền Odoo 19, ACL, Record Rules, multi-company).                                                             | **110%** | Tài liệu cực kỳ công phu, phản hồi review nhanh và Merge đầu tiên đúng hạn 19/12 làm chuẩn cho nhóm.                  |
| **`OD-11`** | **Thủy Nguyễn** (`thuyntt515094-tech`)         |  3   | **PR #2** (4 commits: `69264dd` → `8b09496` · Merged 21/12)                                     | `custom_addons/erp_knowledge_student/` (11 file sạch không BOM, 4 nhóm `Reader/Author/Editor/Manager` dùng `privilege_id`, menu gốc, test Docker `-i`/`-u` pass **`exit code = 0`, `4 tests, 117 queries`**).               | **110%** | Sửa triệt để lỗi BOM/cú pháp, chủ động chạy test thật trên Docker và cập nhật đúng mốc ngày 20/12.                    |
| **`OD-10`** | **Quân Hoàng** (`Louhoang227`)                 |  3   | **PR #6** (3 commits: `07b9e26`, `06f0365`, `a5227d5` · Merged 20/12)                           | `compose.yaml` (`odoo:19.0` + `postgres:15` + `internal_net`), `.env.example`, `config/odoo.conf.example`, `custom_addons/.gitkeep`, `docs/DEPLOYMENT.md` (SHA-256 Image Digests + ảnh/log `db healthy`, `localhost:8069`). | **100%** | Hoàn thành đủ yêu cầu kỹ thuật; cần rút kinh nghiệm nộp PR sớm hơn trong ngày, tránh đẩy quá khuya.                   |
| **`OD-9`**  | **Phan Tấn Phát** (`phatpt518980-del`)         |  5   | **PR #7** (7 commits: `8c0f898` → `27734b1` · Merged 21/12)                                     | `docs/DATA_DICTIONARY.md` (764 dòng, danh mục model, `models.Constraint`, sanitize) và `docs/SWD.md` (494 dòng, sơ đồ kiến trúc, Mermaid `erDiagram`, State Diagrams, JSON API Contract).                                   | **100%** | Tích cực chỉnh sửa đủ 5 nhóm review và kịp deadline 21/12 (nộp cập nhật ngày 20/12 trễ mốc thưởng 10 phút).           |

---

## 3. Các vấn đề gặp phải & Giải pháp xử lý (Issues & Resolutions)

### 3.1. Vấn đề về Quản trị dự án & Teamwork

|   #   | Vấn đề thực tế                                                                                                                                                                      | Ảnh hưởng                                                             | Giải pháp đã áp dụng & Kết quả                                                                                                                                                                         |
| :---: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **1** | Giai đoạn đầu Sprint (17–18/12), có 3/5 thành viên chậm phản hồi và chưa chuyển thẻ sang `In Progress`, gây nguy cơ tắc mốc phụ thuộc `19/12` (`OD-8` → `OD-9`, `OD-10` → `OD-11`). | Có thể làm trễ hạn chốt Gate G0 ngày 21/12.                           | Leader chấn chỉnh kỷ luật trao đổi trên Zalo (18/12), yêu cầu báo cáo tiến độ/Daily Report hằng ngày và chốt mốc bàn giao trung gian `19/12` → cả 6/6 thành viên tăng tốc hoàn thành đúng hạn `21/12`. |
| **2** | Hiểu nhầm phạm vi giữa `OD-9` và `OD-11` (PR #4 ban đầu code add-on thay vì tài liệu thiết kế, ghi sai mã `OD-09` thừa số 0 nên Jira không liên kết).                               | Xung đột trực tiếp với khung add-on của `OD-11` và mất liên kết Jira. | Review minh bạch: đóng PR #4 (giữ code bên fork của Phát để tái sử dụng cho Sprint 2), mở PR #7 đúng phạm vi `DATA_DICTIONARY.md` & `SWD.md` với mã chuẩn `OD-9`.                                      |
| **3** | Một số PR được đẩy khá sát giờ/khuya muộn và quy ước nhánh ban đầu chưa đồng đều (PR #5 tự đóng khi đổi nhánh nhầm `OD-20`).                                                        | Gây áp lực cho khâu review ban đêm của Leader.                        | Quy định rõ ở Sprint 2: nộp PR sớm trong giờ hợp lý để review kỹ, đặt đúng tên nhánh `OD-xx` và điền đầy đủ `.github/PULL_REQUEST_TEMPLATE.md`.                                                        |

### 3.2. Vấn đề kỹ thuật phát hiện & khắc phục qua Code/Doc Review

|    Task     | Lỗi kỹ thuật phát hiện khi Review                                                                                                                                                                                                                                 | Cách khắc phục đã xác minh trước khi Merge                                                                                                                                                                                                                                                           |
| :---------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`OD-7`**  | Tab `Development → Repositories` trên Jira báo `not found` do repo trống chưa có commit gắn key `OD-7`.                                                                                                                                                           | Đẩy root commit `d7d2906` gắn `[OD-7]` → kích hoạt đồng bộ thành công và bật Branch Protection cho `main`.                                                                                                                                                                                           |
| **`OD-8`**  | Lệch bộ trạng thái `erp.knowledge.article.version` giữa §4.2 và §4.5 trong `SRS.md`; dẫn đường link cũ `Odoo/PULL_REQUEST_TEMPLATE.md`.                                                                                                                           | Đồng bộ thống nhất 6 trạng thái (`Draft`, `Pending review`, `Approved`, `Current`, `Historical`, `Rejected`) ở cả 2 mục và trỏ về `.github/PULL_REQUEST_TEMPLATE.md` (`c44c027`).                                                                                                                    |
| **`OD-9`**  | Tham chiếu trực tiếp `hr.department` dù `depends` chưa có `hr`; sơ đồ kiến trúc vẽ AI worker nối thẳng PostgreSQL bỏ qua ACL; thiếu `parent_id`, thiếu Mermaid `erDiagram`, dấu đóng code fence sơ đồ trạng thái AI bị lệch.                                      | Bỏ phụ thuộc cứng `hr.department` (dùng key ổn định + adapter khi có HR), đổi kiến trúc AI worker giao tiếp qua Odoo ORM kèm `requester_id`, bổ sung `parent_id`, các bảng SRS §4.5, `erDiagram`, sửa code fence và thêm sanitize/idempotency (`27734b1`).                                           |
| **`OD-10`** | Lộ mật khẩu mẫu cá nhân trong `.env.example`, dư file rác `config/config/odoo.conf.example`, `DEPLOYMENT.md` ban đầu rỗng rồi dính lỗi escape Markdown (`\#`, `&#x20;`).                                                                                          | Thay mật khẩu bằng placeholder `REPLACE_WITH_A_LONG_RANDOM_PASSWORD`, xóa file rác, thêm `-h 127.0.0.1` vào healthcheck `pg_isready`, làm sạch format `DEPLOYMENT.md` kèm image digest & ảnh/log chạy thật (`a5227d5`).                                                                              |
| **`OD-11`** | Toàn bộ file dính **UTF-8 BOM** gây lỗi parse `__manifest__.py` và `ir.model.access.csv` trên Odoo 19; thiếu `mail` trong `depends`; lệch tên nhóm (`Viewer/Contributor`); thiếu dấu nháy ở `ref(group_knowledge_author)` và sót `group_knowledge_viewer` ở menu. | Lưu sạch 11/11 file ở `UTF-8` không BOM, bổ sung `mail`, đồng bộ 4 nhóm `Reader/Author/Editor/Manager` khớp `ROLE_MATRIX.md`, sửa dấu nháy & menu, chạy test thật `-i`/`-u` trên Docker `OD-10` pass `0 failed / 0 errors` (`3b44617`, `8b09496`).                                                   |
| **`OD-12`** | Còn placeholder phần cứng `[Điền...]` & Ablation 2 viết "hoặc"; `citations.quote` có nguy cơ lộ PII gốc; lẫn logic `cutoff` với thu hồi quyền sau job; lệch quy tắc `no_answer` (câu hỏi nhiều ý) và `insufficient_source` giữa 2 file.                           | Chốt cấu hình máy thực (`CPU 8 luồng, RAM 16 GB, CPU-only`), chốt cứng 2 backbone & 2 Ablation 2, bắt buộc redact PII trong `citations.quote` + UTF-8 `[start, end)`, tách rõ pre-filter `cutoff` & post-retrieval ACL re-check (`expired`), đồng bộ quy tắc ở cả 2 tài liệu (`2ac95aa`, `2a1c4f0`). |

---

## 4. Đánh giá Teamwork & Bài học rút ra (Retrospective)

- **Điểm làm tốt:**
  - Quy trình **Fork → PR → Review kỹ thuật → Sửa lỗi → Merge** hoạt động thực chất: tất cả 5 PR đều qua vòng review kỹ và sửa triệt để lỗi nghiêm trọng trước khi vào `main`.
  - Cả 6/6 thành viên hoàn thành đủ phần việc đúng hạn, họp tuần đầy đủ và tiếp thu góp ý nhanh.
  - Bộ tài liệu Gate G0 (`SRS`, `ROLE_MATRIX`, `DATA_DICTIONARY`, `SWD`, `experiment_protocol`, `DEPLOYMENT`) có độ nhất quán cao, làm nền tảng trực tiếp cho Sprint 2.
- **Điểm cần cải thiện ở Sprint 2:**
  - Chủ động cập nhật tiến độ sớm từ đầu Sprint và nộp PR trước giờ khuya để có thời gian review kỹ lưỡng.
  - Trước khi mở PR, mỗi thành viên tự kiểm tra checklist nhanh: **lưu `UTF-8` không BOM**, **đúng mã `OD-xx` không có số 0 ở trước**, **điền đủ PR template + đính kèm bằng chứng chạy test trên Docker**.

---

## 5. Kế hoạch Tuần tới — `OD Sprint 2` (23/12/2026 – 29/12/2026)

Nhóm giữ nguyên luồng làm việc và phân công chuyên môn đã ổn định từ Sprint 1, tập trung hiện thực **Knowledge Core (`KNW-MF-01..05` & `KNW-RQ-CORE-01..05`)**, phân quyền Odoo 19 và khởi động thu thập dữ liệu **Gate G1**:

| Vai trò / Thành viên                          | Trọng tâm công việc Sprint 2 (23/12 – 29/12/2026)                                                                                                                                                                                                                                                     |
| --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nguyễn Hữu Huy** _(Tech Lead / Integrator)_ | Tạo & khởi động `OD Sprint 2` trên Jira, trình giảng viên duyệt cổng Gate G0, review & merge PR, kiểm tra tích hợp & đảm bảo `main` luôn pass test.                                                                                                                                                   |
| **Phan Tấn Phát** _(Odoo Backend 1)_          | Code models & views lõi (`topic`, `article`, `article.version`, `review.request`, `tag`, `reference`) cho `KNW-MF-01, 02, 04` (cây bài chống cycle, sanitize HTML/Markdown, duyệt 1 cấp chống tự duyệt & `version conflict`, diff & restore tạo revision mới).                                        |
| **Thủy Nguyễn** _(Odoo Backend 2)_            | Hiện thực đầy đủ phân quyền theo `ROLE_MATRIX.md` (ACL, Record Rules multi-company/private/department, chặn RPC/URL/export), `KNW-MF-03` (tìm & đọc theo quyền, `feedback`), `KNW-MF-05` (`article.link`, `archive.request`, hiển thị `unavailable`) và `demo/`/`data/` theo `Knowledge/EXAMPLES.md`. |
| **Quân Hoàng** _(QA / Security & DevOps)_     | Viết bộ automated tests `TransactionCase` / `HttpCase` kiểm thử 5 luồng core, 5 `KNW-RQ-CORE`, phân quyền ordinary user/multi-company/IDOR/thu hồi quyền và kiểm thử install/upgrade trên Docker.                                                                                                     |
| **Kim Yến** _(BA / QA Nghiệp vụ)_             | Xây dựng `docs/TEST_PLAN.md` (bộ test case UAT truy vết `KNW-FR/MF/RQ/AC`), phối hợp cùng Mỹ Tâm rà soát và gán nhãn kiểm chứng độc lập (`double-annotation ≥ 20%` cho G1).                                                                                                                           |
| **Trần Mỹ Tâm** _(AI / Data Engineer)_        | Khởi động **Gate G1**: chốt URL/license dataset công khai, tạo `dataset_manifest.json`, thu thập & làm sạch dữ liệu + gán nhãn `KNW-AI-01` & `KNW-AI-02` theo `docs/LABELING_GUIDE.md` và `experiment_protocol.md`.                                                                                   |

---

## 6. Biên bản Họp Tuần 1 (Weekly Meeting Minutes)

- **Thời gian:** 22:30 ngày 22/12/2026 (Thứ Ba)
- **Hình thức:** Online qua Google Meet
- **Thành phần tham dự:** **Đủ 6/6 thành viên** (Nguyễn Hữu Huy, Kim Yến, Phan Tấn Phát, Quân Hoàng, Thủy Nguyễn, Trần Mỹ Tâm).
- **Nội dung trao đổi & Thống nhất:**
  1. Tổng kết hoàn thành **6/6 task `OD Sprint 1` (Gate G0)** đúng hạn, công bố và thống nhất bảng đánh giá Effort tuần 1 (`Tâm 130%`, `Huy 120%`, `Yến 110%`, `Thủy 110%`, `Quân 100%`, `Phát 100%`).
  2. Rút kinh nghiệm chung về khung giờ nộp PR, quy chuẩn mã `OD-xx`, lỗi `UTF-8 BOM` và yêu cầu báo cáo tiến độ chủ động.
  3. Chốt kế hoạch khởi chạy **`OD Sprint 2` từ 23/12/2026 đến 29/12/2026**, giữ nguyên luồng làm việc và phân công chuyên môn của 6 thành viên.
