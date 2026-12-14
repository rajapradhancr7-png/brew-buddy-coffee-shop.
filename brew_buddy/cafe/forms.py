from django import forms
from .models import MenuItem

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ["name", "description", "category", "price", "is_available"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Cappuccino"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Describe this menu item"}),
            "price": forms.NumberInput(attrs={"min": "0.01", "step": "0.01"}),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price
