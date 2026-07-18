from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.product_search, name="product_search"),
    path("category/<slug:category_slug>/", views.product_list_by_category, name="product_list_by_category"),
    path("product/<slug:product_slug>/", views.product_detail, name="product_detail"),
    path("manage/categories/", views.CategoryListView.as_view(), name="category_list"),
    path("manage/categories/add/", views.CategoryCreateView.as_view(), name="category_add"),
    path("manage/categories/<int:pk>/edit/", views.CategoryUpdateView.as_view(), name="category_edit"),
    path("manage/categories/<int:pk>/delete/", views.CategoryDeleteView.as_view(), name="category_delete"),
    path("manage/products/", views.ProductListView.as_view(), name="product_admin_list"),
    path("manage/products/add/", views.ProductCreateView.as_view(), name="product_add"),
    path("manage/products/<int:pk>/edit/", views.ProductUpdateView.as_view(), name="product_edit"),
    path("manage/products/<int:pk>/delete/", views.ProductDeleteView.as_view(), name="product_delete"),
]
