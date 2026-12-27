from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AgendamentoForm


def criar_agendamento(request):
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Agendamento registrado com sucesso.")
            return redirect("criar_agendamento")
    else:
        form = AgendamentoForm()

    return render(request, "core/agendamento_form.html", {"form": form})
