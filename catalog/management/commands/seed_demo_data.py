from django.core.management.base import BaseCommand

from catalog.models import Category, Product
from orders.models import PaymentMethod, ShippingMethod


class Command(BaseCommand):
    help = "Tạo dữ liệu mẫu (danh mục, sản phẩm, phương thức vận chuyển/thanh toán) để demo hệ thống."

    def handle(self, *args, **options):
        self._seed_shipping_methods()
        self._seed_payment_methods()
        self._seed_categories_and_products()
        self.stdout.write(self.style.SUCCESS("Đã tạo xong dữ liệu mẫu."))

    def _seed_shipping_methods(self):
        methods = [
            {"name": "Giao hàng tiêu chuẩn", "fee": 20000, "estimated_days": 4},
            {"name": "Giao hàng nhanh", "fee": 45000, "estimated_days": 2},
        ]
        for data in methods:
            ShippingMethod.objects.get_or_create(name=data["name"], defaults=data)

    def _seed_payment_methods(self):
        methods = ["Thanh toán khi nhận hàng (COD)", "Chuyển khoản ngân hàng"]
        for name in methods:
            PaymentMethod.objects.get_or_create(name=name)

    def _seed_categories_and_products(self):
        catalog_data = {
            "Thời trang": [
                ("Áo thun nam basic cotton", 189000, 42),
                ("Áo sơ mi nữ công sở", 259000, 30),
                ("Quần jean nam slimfit", 349000, 25),
            ],
            "Văn phòng phẩm": [
                ("Bút bi Thiên Long", 5000, 230),
                ("Sổ tay bìa da A5", 45000, 60),
                ("Bộ dụng cụ học sinh", 89000, 40),
            ],
            "Đồ điện tử": [
                ("Tai nghe Bluetooth", 299000, 15),
                ("Chuột không dây", 179000, 50),
                ("Sạc dự phòng 10000mAh", 359000, 20),
            ],
            "Đồ gia dụng": [
                ("Bình giữ nhiệt 500ml", 129000, 35),
                ("Nồi cơm điện mini", 459000, 12),
            ],
        }

        for category_name, products in catalog_data.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, price, stock in products:
                Product.objects.get_or_create(
                    name=name,
                    defaults={"category": category, "price": price, "stock": stock},
                )
