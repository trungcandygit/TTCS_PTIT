from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from cart.cart import Cart
from catalog.models import Product

from .forms import OrderTrackingForm, PaymentMethodForm, ShippingAddressForm, ShippingMethodForm
from .models import Order, OrderItem, PaymentMethod, ShippingAddress, ShippingMethod

CHECKOUT_SESSION_KEY = "checkout"


def _get_checkout_data(request):
    return request.session.get(CHECKOUT_SESSION_KEY, {})


def checkout_address(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Giỏ hàng của bạn đang trống.")
        return redirect("cart:cart_detail")

    initial = {}
    if request.user.is_authenticated:
        initial = {
            "full_name": request.user.get_full_name() or request.user.username,
            "phone": request.user.phone,
            "email": request.user.email,
            "address": request.user.default_address,
        }

    if request.method == "POST":
        form = ShippingAddressForm(request.POST)
        if form.is_valid():
            checkout_data = _get_checkout_data(request)
            checkout_data["address"] = form.cleaned_data
            request.session[CHECKOUT_SESSION_KEY] = checkout_data
            return redirect("orders:checkout_shipping")
    else:
        form = ShippingAddressForm(initial=initial)

    return render(request, "orders/checkout_address.html", {"form": form, "cart": cart})


def checkout_shipping(request):
    if "address" not in _get_checkout_data(request):
        return redirect("orders:checkout_address")

    if request.method == "POST":
        form = ShippingMethodForm(request.POST)
        if form.is_valid():
            checkout_data = _get_checkout_data(request)
            checkout_data["shipping_method_id"] = form.cleaned_data["shipping_method"].id
            request.session[CHECKOUT_SESSION_KEY] = checkout_data
            return redirect("orders:checkout_payment")
    else:
        form = ShippingMethodForm()

    return render(request, "orders/checkout_shipping.html", {"form": form})


def checkout_payment(request):
    checkout_data = _get_checkout_data(request)
    if "shipping_method_id" not in checkout_data:
        return redirect("orders:checkout_shipping")

    if request.method == "POST":
        form = PaymentMethodForm(request.POST)
        if form.is_valid():
            checkout_data["payment_method_id"] = form.cleaned_data["payment_method"].id
            request.session[CHECKOUT_SESSION_KEY] = checkout_data
            return redirect("orders:checkout_confirm")
    else:
        form = PaymentMethodForm()

    return render(request, "orders/checkout_payment.html", {"form": form})


def checkout_confirm(request):
    cart = Cart(request)
    checkout_data = _get_checkout_data(request)

    if "payment_method_id" not in checkout_data or len(cart) == 0:
        return redirect("orders:checkout_address")

    shipping_method = get_object_or_404(ShippingMethod, id=checkout_data["shipping_method_id"])
    payment_method = get_object_or_404(PaymentMethod, id=checkout_data["payment_method_id"])
    address = checkout_data["address"]

    if request.method == "POST":
        try:
            order = _place_order(request, cart, address, shipping_method, payment_method)
        except ValueError as exc:
            messages.error(request, str(exc))
            return redirect("cart:cart_detail")

        del request.session[CHECKOUT_SESSION_KEY]
        return redirect("orders:order_success", order_code=order.order_code)

    context = {
        "cart": cart,
        "address": address,
        "shipping_method": shipping_method,
        "payment_method": payment_method,
        "total_amount": cart.get_total_price() + shipping_method.fee,
    }
    return render(request, "orders/checkout_confirm.html", context)


@transaction.atomic
def _place_order(request, cart, address, shipping_method, payment_method):
    subtotal = cart.get_total_price()
    order = Order.objects.create(
        user=request.user if request.user.is_authenticated else None,
        shipping_method=shipping_method,
        payment_method=payment_method,
        subtotal=subtotal,
        shipping_fee=shipping_method.fee,
        total_amount=subtotal + shipping_method.fee,
    )
    ShippingAddress.objects.create(order=order, **address)

    for row in cart:
        product = Product.objects.select_for_update().get(id=row["product"].id)
        if product.stock < row["quantity"]:
            raise ValueError(f"Sản phẩm \"{product.name}\" không đủ số lượng trong kho.")
        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            price=row["price"],
            quantity=row["quantity"],
        )
        product.stock -= row["quantity"]
        product.save()

    cart.clear()
    return order


def order_success(request, order_code):
    order = get_object_or_404(Order, order_code=order_code)
    return render(request, "orders/order_success.html", {"order": order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, "orders/order_history.html", {"orders": orders})


def order_tracking(request):
    order = None
    searched = False

    if request.method == "POST":
        form = OrderTrackingForm(request.POST)
        searched = True
        if form.is_valid():
            order = Order.objects.filter(
                order_code=form.cleaned_data["order_code"].strip().upper(),
                shipping_address__phone=form.cleaned_data["phone"].strip(),
            ).first()
            if order is None:
                messages.error(request, "Không tìm thấy đơn hàng, vui lòng kiểm tra lại thông tin.")
    else:
        form = OrderTrackingForm()

    return render(request, "orders/order_tracking.html", {"form": form, "order": order, "searched": searched})
