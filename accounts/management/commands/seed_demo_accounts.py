from django.core.management.base import BaseCommand

from accounts.models import User


class Command(BaseCommand):
    help = "Tạo sẵn tài khoản quản trị viên và khách hàng mẫu để demo hệ thống."

    def handle(self, *args, **options):
        self._create_admin()
        self._create_customer()
        self.stdout.write(self.style.SUCCESS("Đã tạo xong tài khoản mẫu."))

    def _create_admin(self):
        user, created = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@ptitshop.vn",
                "is_staff": True,
                "is_superuser": True,
                "phone": "0900000001",
            },
        )
        if created:
            user.set_password("Admin@123456")
            user.save()
            self.stdout.write("Đã tạo tài khoản quản trị: admin / Admin@123456")
        else:
            self.stdout.write("Tài khoản admin đã tồn tại, bỏ qua.")

    def _create_customer(self):
        user, created = User.objects.get_or_create(
            username="khachhang",
            defaults={
                "email": "khachhang@example.com",
                "first_name": "Văn",
                "last_name": "Nguyễn",
                "phone": "0912345678",
                "default_address": "Số 96, Trần Phú, Hà Đông, Hà Nội",
            },
        )
        if created:
            user.set_password("Khachhang@123")
            user.save()
            self.stdout.write("Đã tạo tài khoản khách hàng: khachhang / Khachhang@123")
        else:
            self.stdout.write("Tài khoản khachhang đã tồn tại, bỏ qua.")
