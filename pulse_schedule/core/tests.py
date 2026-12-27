from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import AgendamentoForm
from .models import Agendamento


class AgendamentoFormTests(TestCase):
    def test_accepts_future_appointment(self):
        future = (timezone.now() + timedelta(days=2)).replace(second=0, microsecond=0)
        form = AgendamentoForm(data={
            "cliente": " Cliente Teste ",
            "data_hora": future.strftime("%Y-%m-%dT%H:%M"),
            "servico": " Corte ",
        })
        self.assertTrue(form.is_valid(), form.errors)
        appointment = form.save()
        self.assertEqual(appointment.cliente, "Cliente Teste")
        self.assertEqual(appointment.servico, "Corte")

    def test_rejects_past_appointment(self):
        past = (timezone.now() - timedelta(days=1)).replace(second=0, microsecond=0)
        form = AgendamentoForm(data={
            "cliente": "Cliente",
            "data_hora": past.strftime("%Y-%m-%dT%H:%M"),
            "servico": "Corte",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("data_hora", form.errors)

    def test_create_view_redirects_after_success(self):
        future = (timezone.now() + timedelta(days=3)).replace(second=0, microsecond=0)
        response = self.client.post(reverse("criar_agendamento"), {
            "cliente": "Cliente",
            "data_hora": future.strftime("%Y-%m-%dT%H:%M"),
            "servico": "Consulta",
        })
        self.assertRedirects(response, reverse("criar_agendamento"))
        self.assertEqual(Agendamento.objects.count(), 1)

    def test_create_view_displays_form(self):
        response = self.client.get(reverse("criar_agendamento"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Agendar serviço")
