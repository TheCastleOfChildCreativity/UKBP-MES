from django.forms import ModelForm, Textarea, TextInput

from app.models import Details, Work_pieces, Stages


class DetailsForm(ModelForm):
    class Meta:
        model = Details
        fields = ["name", "type", "stages"]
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


class StagesForm(ModelForm):
    class Meta:
        model = Stages
        fields = ["name"]
        widgets = {
            "name": TextInput(attrs={"placeholder": "Название стадии"}),
        }
