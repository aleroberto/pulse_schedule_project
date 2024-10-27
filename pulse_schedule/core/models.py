from django.db import models

class Agendamento(models.Model):
    cliente = models.CharField(max_length=100)
    data_hora = models.DateTimeField()
    servico = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.cliente} - {self.data_hora} - {self.servico}"

