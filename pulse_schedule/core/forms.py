# pulse_schedule/core/forms.py

from django import forms
from .models import Agendamento

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ['cliente', 'data_hora', 'servico']

        vendas = 1000
        bonus = 0 if vendas >= 1000 else 50
        print(bonus)
        


#dizer se ganhou e se nao ganhu diaer qnto falta
        vendas_total = 1
        vendas_meta = 10
        bonus_mes = True if vendas_total >= vendas_meta else print(f"Faltam: {vendas_meta - vendas_total}")