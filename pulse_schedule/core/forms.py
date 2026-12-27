from django import forms
from django.utils import timezone

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    data_hora = forms.DateTimeField(
        label="Data e horário",
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
    )

    class Meta:
        model = Agendamento
        fields = ["cliente", "data_hora", "servico"]
        labels = {
            "cliente": "Nome",
            "servico": "Serviço",
        }
        widgets = {
            "cliente": forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Seu nome"}),
            "servico": forms.TextInput(attrs={"placeholder": "Serviço desejado"}),
        }

    def clean_data_hora(self):
        value = self.cleaned_data["data_hora"]
        if value <= timezone.now():
            raise forms.ValidationError("Escolha uma data e horário futuros.")
        return value
