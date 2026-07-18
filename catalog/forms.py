from django import forms

from .models import Category, Product


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "description", "image"]
        labels = {
            "name": "Tên danh mục",
            "description": "Mô tả",
            "image": "Ảnh đại diện",
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "category", "description", "price", "stock", "image"]
        labels = {
            "name": "Tên sản phẩm",
            "category": "Danh mục",
            "description": "Mô tả",
            "price": "Giá bán",
            "stock": "Số lượng tồn kho",
            "image": "Hình ảnh",
        }
        widgets = {
            "category": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError("Giá sản phẩm phải lớn hơn 0.")
        return price
