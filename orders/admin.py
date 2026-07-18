from django.contrib import admin

from .models import Order, OrderItem, PaymentMethod, ShippingAddress, ShippingMethod


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "price", "quantity")


class ShippingAddressInline(admin.StackedInline):
    model = ShippingAddress
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_code", "user", "status", "total_amount", "created_at")
    list_filter = ("status", "shipping_method", "payment_method")
    list_editable = ("status",)
    search_fields = ("order_code",)
    inlines = [ShippingAddressInline, OrderItemInline]


@admin.register(ShippingMethod)
class ShippingMethodAdmin(admin.ModelAdmin):
    list_display = ("name", "fee", "estimated_days", "is_active")


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
