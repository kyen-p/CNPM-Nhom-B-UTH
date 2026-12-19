\# Hướng dẫn triển khai Odoo 19.0 + PostgreSQL 15 bằng Docker Compose \[OD-10]



\## 1. Image Digest thực tế

Kiểm tra bằng docker image inspect:

odoo:19.0: odoo@sha256:0b0bac1f55c6d36fbad228601eba490ba7ac819d8e08eb8c25221675ebc10de7

postgres:15: postgres@sha256:3b20550d48c2ef3e63b1ad306b2189e13cea84344278a91d40ad1ece79ccea81





\## 2. Yêu cầu hệ thống

Windows: Docker Desktop bật backend WSL 2.

macOS: Docker Desktop (Intel hoặc Apple Silicon).

Git đã cài đặt.





\## 3. Các bước cài đặt từ đầu



\### Bước 1: Clone repository

git clone \[https://github.com/nguyenhuy1232006-collab/CNPM-Nhom-B-UTH.git](https://github.com/nguyenhuy1232006-collab/CNPM-Nhom-B-UTH.git)

cd CNPM-Nhom-B-UTH



\### Bước 2: Tạo file .env và config/odoo.conf từ file mẫu

\*\*Lưu ý quan trọng:\*\* Phải tạo \*\*file\*\* `config/odoo.conf` \*\*trước\*\* khi chạy `docker compose up -d`. Nếu file chưa tồn tại, Docker sẽ tự tạo thành một \*\*thư mục\*\* tên `odoo.conf` gây lỗi mount.





Windows (PowerShell):



&#x20; 

&#x20; Copy-Item .env.example .env

&#x20; Copy-Item config\\odoo.conf.example config\\odoo.conf

&#x20; 

macOS / Linux (Bash):



&#x20; 

&#x20; cp .env.example .env

&#x20; cp config/odoo.conf.example config/odoo.conf

&#x20; 



Mở .env và config/odoo.conf để thay mật khẩu riêng (không commit 2 file này lên Git vì đã có trong .gitignore).



\### Bước 3: Kiểm tra cấu hình và khởi chạy Docker

docker compose config --quiet

docker compose up -d

docker compose ps

Đảm bảo container db ở trạng thái healthy và web mở cổng 127.0.0.1:8069->8069/tcp.



\### Bước 4: Tạo Database odoo\_lab và odoo\_test

Mở trình duyệt: http://localhost:8069/web/database/manager

Nhập Master Password (chính là admin\_passwd trong config/odoo.conf).

Tạo database \*\*odoo\_lab\*\* (dùng để chạy lab/demo) và \*\*odoo\_test\*\* (dùng để chạy test tự động).





\## 4. Lệnh cài đặt, nâng cấp và kiểm thử addon

Cài đặt và chạy unit test cho addon erp\_knowledge\_student trên database odoo\_test:

docker compose run --rm web odoo -d odoo\_test -i erp\_knowledge\_student --test-enable --stop-after-init --no-http

Khi cần nâng cấp (upgrade) sau khi sửa code addon, đổi -i thành -u:

docker compose run --rm web odoo -d odoo\_test -u erp\_knowledge\_student --test-enable --stop-after-init --no-http



\## 5. Hướng dẫn Backup \& Restore database (ZIP)

Backup:



&#x20; 1. Truy cập http://localhost:8069/web/database/manager.

&#x20; 2. Chọn nút Backup bên cạnh database cần sao lưu (ví dụ odoo\_lab).

&#x20; 3. Nhập Master Password, chọn định dạng zip (includes filestore) → bấm Backup để tải file .zip về máy.

Restore:



&#x20; 1. Truy cập http://localhost:8069/web/database/manager.

&#x20; 2. Bấm Restore Database.

&#x20; 3. Nhập Master Password, chọn file .zip đã backup, đặt tên Database Name mới → bấm Continue.

