# pulse_schedule/core/forms.py

from django import forms
from .models import Agendamento

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ['cliente', 'data_hora', 'servico']
