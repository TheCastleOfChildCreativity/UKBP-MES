from django import forms
from django.forms import ModelForm, TextInput, Textarea, SplitDateTimeWidget

from .models import Details


class DetailsForm(ModelForm):
    created_at = forms.SplitDateTimeField(
        widget=SplitDateTimeWidget(
            date_attrs={"type": "date"},
            time_attrs={"type": "time"},
        ),
    )
    updated_at = forms.SplitDateTimeField(
        widget=SplitDateTimeWidget(
            date_attrs={"type": "date"},
            time_attrs={"type": "time"},
        ),
    )

    class Meta:
        model = Details
        fields = ["name", "type", "created_at", "updated_at", "stages"]
        widgets = {
            "name": TextInput(attrs={"placeholder": "Название детали"}),
            "type": Textarea(attrs={"placeholder": "Тип детали"}),
        }
