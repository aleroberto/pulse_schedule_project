from django.contrib import admin

from .models import Agendamento


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ("cliente", "servico", "data_hora")
    list_filter = ("servico", "data_hora")
    search_fields = ("cliente", "servico")
    ordering = ("data_hora",)
