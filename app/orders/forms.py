from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control shadow-sm', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control shadow-sm', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control shadow-sm', 'placeholder': 'Email Address'}),
            'address': forms.TextInput(attrs={'class': 'form-control shadow-sm', 'placeholder': 'Street Address, Apartment, etc.'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control shadow-sm', 'placeholder': '6-digit Pincode'}),
            'city': forms.TextInput(attrs={'class': 'form-control shadow-sm', 'placeholder': 'City/Town'}),
        }
