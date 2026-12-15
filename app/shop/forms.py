from django import forms
from .models import Review

PRODUCT_QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 11)]

class CartAddProductForm(forms.Form):
    size = forms.ChoiceField(
        choices=[], 
        widget=forms.Select(attrs={'class': 'form-select shadow-sm'})
    )
    quantity = forms.TypedChoiceField(
        choices=PRODUCT_QUANTITY_CHOICES,
        coerce=int,
        widget=forms.Select(attrs={'class': 'form-select shadow-sm'})
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )

    def __init__(self, *args, **kwargs):
        product = kwargs.pop('product', None)
        super().__init__(*args, **kwargs)
        if product:
            self.fields['size'].choices = [(s.name, s.name) for s in product.sizes.all()]
        else:
            # Fallback for general usage
            self.fields['size'].widget = forms.HiddenInput()
            self.fields['size'].required = False

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, str(i)) for i in range(1, 6)], attrs={'class': 'form-select shadow-sm'}),
            'comment': forms.Textarea(attrs={'class': 'form-control shadow-sm', 'rows': 3, 'placeholder': 'Write your experience...'}),
        }
