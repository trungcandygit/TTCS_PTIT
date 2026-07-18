from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [
    path("checkout/address/", views.checkout_address, name="checkout_address"),
    path("checkout/shipping/", views.checkout_shipping, name="checkout_shipping"),
    path("checkout/payment/", views.checkout_payment, name="checkout_payment"),
    path("checkout/confirm/", views.checkout_confirm, name="checkout_confirm"),
    path("success/<str:order_code>/", views.order_success, name="order_success"),
    path("history/", views.order_history, name="order_history"),
    path("tracking/", views.order_tracking, name="order_tracking"),
]
