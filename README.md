# PTIT SHOP — Website thương mại điện tử bằng Django

Đồ án Thực tập cơ sở — Học viện Công nghệ Bưu chính Viễn thông, Khoa Công nghệ Thông tin 1.

- **Đề tài:** Xây dựng ứng dụng website thương mại điện tử bằng Django (Python)
- **Sinh viên:** Phan Thanh Thái — MSSV: K23DTCN407
- **Lớp:** D23TXCN07-K
- **GVHD:** TS. Nguyễn Đình Hiến

## Giới thiệu

PTIT Shop là một website thương mại điện tử tối giản được xây dựng trên nền tảng Django, tập trung vào hai
module nghiệp vụ chính:

1. **Module Đặt hàng** — xem sản phẩm theo danh mục, quản lý giỏ hàng (session), chọn phương thức vận chuyển
   và thanh toán, checkout cho cả khách đã đăng nhập lẫn khách vãng lai (guest checkout), xác nhận đơn hàng,
   xem lịch sử và tra cứu đơn hàng theo mã đơn + số điện thoại.
2. **Module Quản lý sản phẩm** — CRUD danh mục và sản phẩm dành cho quản trị viên (`is_staff`), gán/đổi danh
   mục cho sản phẩm.

## Công nghệ sử dụng

- Python 3.10+, Django 5.x
- SQLite (mặc định, có thể đổi sang PostgreSQL/MySQL qua biến môi trường)
- Bootstrap 5, django-crispy-forms
- Pillow (xử lý ảnh sản phẩm)

> Lưu ý: SQLite không phải cài đặt riêng, nó đã có sẵn trong Python (module `sqlite3` chuẩn). Chỉ cần cài
> Python và các gói trong `requirements.txt` là chạy được, không cần cài MySQL/PostgreSQL hay bất kỳ server
> cơ sở dữ liệu nào khác.

## Cấu trúc thư mục

```
TTCS_PTIT/
├── manage.py
├── requirements.txt
├── ecommerce/          # settings, urls, wsgi/asgi của project
├── accounts/           # User model tùy biến, đăng ký/đăng nhập/hồ sơ
├── catalog/            # Category, Product, trang chủ, quản trị danh mục/sản phẩm
├── cart/                # Giỏ hàng lưu trong session
├── orders/              # Checkout, đơn hàng, vận chuyển, thanh toán, tra cứu
├── templates/           # Template HTML dùng chung cho toàn bộ project
├── static/               # CSS/JS tĩnh
└── media/                # Ảnh sản phẩm/danh mục do người dùng tải lên
```

## Cài đặt và chạy thử

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env            # tùy chỉnh SECRET_KEY nếu cần

python manage.py migrate
python manage.py seed_demo_data     # tạo danh mục/sản phẩm/PT vận chuyển/thanh toán mẫu
python manage.py seed_demo_accounts # tạo sẵn tài khoản admin + khách hàng mẫu

python manage.py runserver
```

Truy cập:

- Trang chủ: http://127.0.0.1:8000/
- Trang quản trị Django: http://127.0.0.1:8000/admin/
- Trang quản lý danh mục/sản phẩm (tài khoản staff): http://127.0.0.1:8000/manage/categories/

## Hướng dẫn cài đặt trên macOS (từ đầu)

Dành cho máy Mac chưa từng cài công cụ dòng lệnh. Mở **Terminal**, gõ **từng lệnh một, Enter, đợi xong rồi mới
gõ lệnh tiếp theo** — không dán nguyên khối nhiều dòng cùng lúc (zsh không tự hiểu dòng bắt đầu bằng `#` là
comment khi gõ tương tác, dễ gây lỗi lặt vặt).

**Bước 1 — Cài Xcode Command Line Tools (bắt buộc để `git` chạy được):**

```
xcode-select --install
```

Một popup "Installing software" sẽ hiện lên trên màn hình (ngoài Terminal) — bấm **Install** và đợi tải/cài
xong (vài phút tùy mạng), đây là cách nhanh nhất, không cần tải cả bộ Xcode IDE. Sau khi popup đóng, kiểm tra:

```
git --version
```

Phải in ra số phiên bản (ví dụ `git version 2.39.3 (Apple Git-145)`) thì mới qua bước 2. Nếu Terminal báo
"command line tools are already installed" mà `git --version` vẫn lỗi, chạy:

```
sudo rm -rf /Library/Developer/CommandLineTools
xcode-select --install
```

**Bước 2 — Clone repo và vào đúng branch:**

```
cd ~/Desktop
git clone https://github.com/trungcandygit/TTCS_PTIT.git
cd TTCS_PTIT
git checkout claude/django-ecommerce-website-ymx6a1
```

**Bước 3 — Tạo virtual environment và cài thư viện:**

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Sau `source venv/bin/activate`, đầu dòng lệnh phải hiện `(venv)` phía trước thì mới đúng.

**Bước 4 — Tạo file cấu hình và khởi tạo database:**

```
cp .env.example .env
python manage.py migrate
python manage.py seed_demo_data
python manage.py seed_demo_accounts
```

**Bước 5 — Chạy server:**

```
python manage.py runserver
```

Mở trình duyệt vào **http://127.0.0.1:8000/**. Dừng server bằng `Ctrl+C`.

Lần sau mở lại project, không cần làm lại từ đầu — chỉ cần:

```
cd ~/Desktop/TTCS_PTIT
source venv/bin/activate
python manage.py runserver
```

## Hướng dẫn cài đặt trên Windows (từ đầu)

Dành cho máy Windows chưa từng cài Python/Git. Mở **PowerShell** (bấm Start, gõ "PowerShell", mở lên) rồi gõ
**từng lệnh một, Enter, đợi xong rồi mới gõ lệnh tiếp theo**.

**Bước 0 — Cài Python và Git (nếu chưa có):**

- Tải Python tại https://www.python.org/downloads/ → khi cài **nhớ tick vào ô "Add python.exe to PATH"** ở màn
  hình đầu tiên rồi mới bấm Install Now.
- Tải Git for Windows tại https://git-scm.com/download/win → cài theo mặc định (bấm Next liên tục).

Sau khi cài xong cả hai, **đóng PowerShell cũ và mở PowerShell mới** (để PATH được nạp lại), rồi kiểm tra:

```
python --version
git --version
```

Cả hai phải in ra số phiên bản thì mới qua bước tiếp theo.

**Bước 1 — Clone repo và vào đúng branch:**

```
cd Desktop
git clone https://github.com/trungcandygit/TTCS_PTIT.git
cd TTCS_PTIT
git checkout claude/django-ecommerce-website-ymx6a1
```

**Bước 2 — Tạo virtual environment và cài thư viện:**

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Sau `venv\Scripts\activate`, đầu dòng lệnh phải hiện `(venv)` phía trước thì mới đúng. Nếu PowerShell báo lỗi
đỏ kiểu "không thể chạy script vì đã tắt Execution Policy", chạy lệnh sau rồi thử activate lại:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**Bước 3 — Tạo file cấu hình và khởi tạo database:**

```
copy .env.example .env
python manage.py migrate
python manage.py seed_demo_data
python manage.py seed_demo_accounts
```

**Bước 4 — Chạy server:**

```
python manage.py runserver
```

Mở trình duyệt vào **http://127.0.0.1:8000/**. Dừng server bằng `Ctrl+C`.

Lần sau mở lại project, không cần làm lại từ đầu — chỉ cần:

```
cd Desktop\TTCS_PTIT
venv\Scripts\activate
python manage.py runserver
```

## Tài khoản mẫu

Lệnh `seed_demo_accounts` tạo sẵn hai tài khoản để đăng nhập thử ngay (đổi mật khẩu nếu deploy thật):

| Vai trò | Username | Mật khẩu |
| --- | --- | --- |
| Quản trị viên | `admin` | `Admin@123456` |
| Khách hàng | `khachhang` | `Khachhang@123` |

Đăng nhập bằng `admin` tại `/accounts/login/` rồi vào mục **Quản trị** trên thanh điều hướng để quản lý danh
mục/sản phẩm bằng giao diện riêng của project (không dùng Django Admin). Muốn tạo thêm superuser khác thì dùng
`python manage.py createsuperuser`.

## Ghi chú

Đây là bản demo phục vụ mục đích học tập, chưa tích hợp cổng thanh toán trực tuyến thực tế. Phương thức
"Chuyển khoản ngân hàng" chỉ hiển thị thông tin thủ công, đơn hàng luôn được tạo với trạng thái *Chờ xử lý*.
