from django import forms
from django.forms import ModelForm, SplitDateTimeWidget, Textarea, TextInput

from .models import Details, Work_pieces, History_operation, Stages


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


class WorkPiecesForm(ModelForm):
    class Meta:
        model = Work_pieces
        fields = ["detail", "current_stage", "status"]
        widgets = {
            "status": Textarea(attrs={"placeholder": "Статус"}),
        }


class HistoryForm(ModelForm):
    class Meta:
        model = History_operation
        fields = ["work_piece", "stage"]


class StagesForm(ModelForm):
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
        model = Stages
        fields = ["name", "created_at", "updated_at"]
        widgets = {
            "name": TextInput(attrs={"placeholder": "Название стадии"}),
        }
