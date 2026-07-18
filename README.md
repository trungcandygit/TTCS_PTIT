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
python manage.py createsuperuser
python manage.py seed_demo_data # tạo danh mục/sản phẩm/PT vận chuyển/thanh toán mẫu

python manage.py runserver
```

Truy cập:

- Trang chủ: http://127.0.0.1:8000/
- Trang quản trị Django: http://127.0.0.1:8000/admin/
- Trang quản lý danh mục/sản phẩm (tài khoản staff): http://127.0.0.1:8000/manage/categories/

## Tài khoản quản trị

Sau khi chạy `createsuperuser`, đăng nhập bằng tài khoản đó tại `/accounts/login/` rồi vào mục **Quản trị** trên
thanh điều hướng để quản lý danh mục và sản phẩm bằng giao diện riêng (không dùng Django Admin).

## Ghi chú

Đây là bản demo phục vụ mục đích học tập, chưa tích hợp cổng thanh toán trực tuyến thực tế. Phương thức
"Chuyển khoản ngân hàng" chỉ hiển thị thông tin thủ công, đơn hàng luôn được tạo với trạng thái *Chờ xử lý*.
