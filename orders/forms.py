from django import forms

from .models import Order, PaymentMethod, ShippingAddress, ShippingMethod


class ShippingAddressForm(forms.ModelForm):
    class Meta:
        model = ShippingAddress
        fields = ["full_name", "phone", "email", "address"]
        labels = {
            "full_name": "Họ và tên",
            "phone": "Số điện thoại",
            "email": "Email (tùy chọn)",
            "address": "Địa chỉ giao hàng",
        }
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        digits = phone.replace(" ", "")
        if not digits.isdigit() or len(digits) < 9:
            raise forms.ValidationError("Số điện thoại không hợp lệ.")
        return digits


class ShippingMethodForm(forms.Form):
    shipping_method = forms.ModelChoiceField(
        queryset=ShippingMethod.objects.filter(is_active=True),
        widget=forms.RadioSelect,
        empty_label=None,
        label="Phương thức vận chuyển",
    )


class PaymentMethodForm(forms.Form):
    payment_method = forms.ModelChoiceField(
        queryset=PaymentMethod.objects.filter(is_active=True),
        widget=forms.RadioSelect,
        empty_label=None,
        label="Phương thức thanh toán",
    )


class OrderTrackingForm(forms.Form):
    order_code = forms.CharField(max_length=20, label="Mã đơn hàng")
    phone = forms.CharField(max_length=15, label="Số điện thoại")
