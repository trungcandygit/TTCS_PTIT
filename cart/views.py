from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from catalog.models import Product

from .cart import Cart
from .forms import AddToCartForm


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = AddToCartForm(request.POST)

    if form.is_valid():
        quantity = form.cleaned_data["quantity"]
        already_in_cart = cart.cart.get(str(product.id), {}).get("quantity", 0)

        if not product.is_in_stock(already_in_cart + quantity):
            messages.error(request, f"Số lượng sản phẩm \"{product.name}\" trong kho không đủ.")
            return redirect(product.get_absolute_url())

        cart.add(product=product, quantity=quantity)
        messages.success(request, f"Đã thêm \"{product.name}\" vào giỏ hàng.")
    else:
        messages.error(request, "Số lượng không hợp lệ.")

    return redirect("cart:cart_detail")


@require_POST
def cart_update(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    try:
        quantity = int(request.POST.get("quantity", 1))
    except ValueError:
        quantity = 1

    if quantity < 1:
        cart.remove(product)
    elif not product.is_in_stock(quantity):
        messages.error(request, f"Số lượng sản phẩm \"{product.name}\" trong kho không đủ.")
    else:
        cart.add(product=product, quantity=quantity, update_quantity=True)

    return redirect("cart:cart_detail")


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f"Đã xóa \"{product.name}\" khỏi giỏ hàng.")
    return redirect("cart:cart_detail")


def cart_detail(request):
    cart = Cart(request)
    return render(request, "cart/detail.html", {"cart": cart})
