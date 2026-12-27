from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Agendamento(models.Model):
    cliente = models.CharField(max_length=100)
    data_hora = models.DateTimeField(db_index=True)
    servico = models.CharField(max_length=100)

    class Meta:
        ordering = ["data_hora", "cliente"]
        verbose_name = "agendamento"
        verbose_name_plural = "agendamentos"

    def clean(self):
        super().clean()
        if self.cliente:
            self.cliente = self.cliente.strip()
            if not self.cliente:
                raise ValidationError({"cliente": "Informe o nome do cliente."})
        if self.servico:
            self.servico = self.servico.strip()
            if not self.servico:
                raise ValidationError({"servico": "Informe o serviço."})
        if self.data_hora and self.data_hora <= timezone.now():
            raise ValidationError({"data_hora": "Escolha uma data e horário futuros."})

    def __str__(self):
        return f"{self.cliente} — {self.data_hora:%d/%m/%Y %H:%M} — {self.servico}"
