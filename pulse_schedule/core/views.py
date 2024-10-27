from django.shortcuts import render, redirect
from .forms import AgendamentoForm

def criar_agendamento(request):
    if request.method == 'POST':
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('agendamentos_lista')  
    else:
        form = AgendamentoForm()
    return render(request, 'core/agendamento_form.html', {'form': form})

