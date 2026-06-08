from django import forms
from webapp.models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'category', 'price', 'remainder', 'image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({'class': 'form-control'})

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'slug']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({'class': 'form-control'})

class ProductSearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        label="Поиск товара",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Поиск товара по названию'
        })
    )