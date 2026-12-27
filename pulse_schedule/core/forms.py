from django import forms
from django.utils import timezone

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ["cliente", "data_hora", "servico"]
        labels = {
            "cliente": "Nome",
            "data_hora": "Data e horário",
            "servico": "Serviço",
        }
        widgets = {
            "cliente": forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Seu nome"}),
            "data_hora": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "servico": forms.TextInput(attrs={"placeholder": "Serviço desejado"}),
        }
        input_formats = ["%Y-%m-%dT%H:%M"]

    def clean_data_hora(self):
        value = self.cleaned_data["data_hora"]
        if value <= timezone.now():
            raise forms.ValidationError("Escolha uma data e horário futuros.")
        return value
