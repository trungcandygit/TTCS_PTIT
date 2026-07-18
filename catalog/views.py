from django.contrib import messages
from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CategoryForm, ProductForm
from .models import Category, Product


def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(stock__gt=0).select_related("category")[:12]
    return render(request, "catalog/home.html", {"categories": categories, "products": products})


def product_list_by_category(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category, stock__gt=0)
    categories = Category.objects.all()
    return render(
        request,
        "catalog/product_list.html",
        {"category": category, "categories": categories, "products": products},
    )


def product_detail(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug)
    related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]
    return render(request, "catalog/product_detail.html", {"product": product, "related_products": related_products})


def product_search(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.none()
    if query:
        products = Product.objects.filter(Q(name__icontains=query) | Q(description__icontains=query))
    categories = Category.objects.all()
    return render(
        request,
        "catalog/search_results.html",
        {"products": products, "query": query, "categories": categories},
    )


class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff


class CategoryListView(StaffRequiredMixin, ListView):
    model = Category
    template_name = "catalog/admin/category_list.html"
    context_object_name = "categories"


class CategoryCreateView(StaffRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "catalog/admin/category_form.html"
    success_url = reverse_lazy("catalog:category_list")

    def form_valid(self, form):
        messages.success(self.request, "Đã thêm danh mục mới.")
        return super().form_valid(form)


class CategoryUpdateView(StaffRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "catalog/admin/category_form.html"
    success_url = reverse_lazy("catalog:category_list")

    def form_valid(self, form):
        messages.success(self.request, "Đã cập nhật danh mục.")
        return super().form_valid(form)


class CategoryDeleteView(StaffRequiredMixin, DeleteView):
    model = Category
    template_name = "catalog/admin/category_confirm_delete.html"
    success_url = reverse_lazy("catalog:category_list")

    def post(self, request, *args, **kwargs):
        category = self.get_object()
        if category.products.exists():
            messages.error(request, "Không thể xóa danh mục vì vẫn còn sản phẩm thuộc danh mục này.")
            return redirect("catalog:category_list")
        messages.success(request, "Đã xóa danh mục.")
        return super().post(request, *args, **kwargs)


class ProductListView(StaffRequiredMixin, ListView):
    model = Product
    template_name = "catalog/admin/product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        return Product.objects.select_related("category").order_by("-created_at")


class ProductCreateView(StaffRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = "catalog/admin/product_form.html"
    success_url = reverse_lazy("catalog:product_admin_list")

    def form_valid(self, form):
        messages.success(self.request, "Đã thêm sản phẩm mới.")
        return super().form_valid(form)


class ProductUpdateView(StaffRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "catalog/admin/product_form.html"
    success_url = reverse_lazy("catalog:product_admin_list")

    def form_valid(self, form):
        messages.success(self.request, "Đã cập nhật sản phẩm.")
        return super().form_valid(form)


class ProductDeleteView(StaffRequiredMixin, DeleteView):
    model = Product
    template_name = "catalog/admin/product_confirm_delete.html"
    success_url = reverse_lazy("catalog:product_admin_list")

    def post(self, request, *args, **kwargs):
        messages.success(request, "Đã xóa sản phẩm.")
        return super().post(request, *args, **kwargs)
