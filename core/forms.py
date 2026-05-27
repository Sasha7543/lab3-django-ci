from django import forms

from .models import LeadRequest


class LeadRequestForm(forms.ModelForm):
    class Meta:
        model = LeadRequest
        fields = ["full_name", "company", "email", "phone", "service", "message"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control"}),
            "company": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "service": forms.Select(attrs={"class": "form-select"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
        }
