# Pulse Schedule

Aplicação web inicial de agendamento construída com Django. O escopo atualmente implementado permite registrar uma solicitação com nome do cliente, serviço e data/horário.

> **Status:** protótipo funcional em evolução. Não há, no código atual, integração implementada com Google Calendar, envio via SendGrid, gestão de profissionais/escala, cancelamento ou remarcação. Esses itens não são anunciados como recursos disponíveis.

## Funcionalidades presentes

- Formulário de solicitação de agendamento.
- Validação no servidor para campos obrigatórios e data/horário futuro.
- Persistência local em SQLite.
- Confirmação após o envio (padrão Post/Redirect/Get).
- Consulta administrativa dos registros pelo Django Admin.

## Tecnologias

- Python
- Django 5.2
- SQLite para desenvolvimento local
- HTML e CSS

## Executar localmente

Requer Python 3.10 ou superior.

```bash
git clone https://github.com/aleroberto/pulse_schedule_project.git
cd pulse_schedule_project

python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate

pip install -r requirements.txt
cd pulse_schedule
python manage.py migrate
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/agendar/`.

Para acessar o Django Admin, crie um usuário com `python manage.py createsuperuser` e abra `/admin/`.

## Configuração de segurança

A chave Django não deve ser armazenada no código. Configure as variáveis de ambiente antes de executar fora do ambiente local:

- `DJANGO_SECRET_KEY`: chave aleatória e privada.
- `DJANGO_DEBUG=false`: desativa o modo de desenvolvimento.
- `DJANGO_ALLOWED_HOSTS`: hosts permitidos separados por vírgula.
- `DJANGO_CSRF_TRUSTED_ORIGINS`: origens HTTPS confiáveis, separadas por vírgula.
- `DJANGO_SECURE_SSL_REDIRECT`: redirecionamento HTTPS em produção.

O modo local usa uma chave fixa apenas para desenvolvimento. Ela não deve ser usada em produção. Como uma chave anterior esteve versionada no histórico, gere uma nova chave e invalide sessões existentes caso o projeto tenha sido executado em ambiente compartilhado.

## Testes

```bash
python manage.py test
```

## Estrutura

```text
pulse_schedule/
├── core/
│   ├── migrations/
│   ├── templates/core/
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── pulse_schedule/
│   └── settings.py
└── manage.py
```

## Limitações e próximos passos

1. Modelar profissionais, serviços e disponibilidade.
2. Definir regra de conflito para impedir dois agendamentos no mesmo recurso/horário.
3. Adicionar estados do agendamento e fluxos autenticados de cancelamento/remarcação.
4. Implementar notificações somente após definir provedor e configuração segura.
5. Avaliar integração com calendário e banco gerenciado.
6. Adicionar proteção contra spam, rate limiting, política de privacidade e retenção de dados.

A aplicação é um protótipo e ainda não deve ser utilizada para receber dados reais de clientes em produção sem controles adicionais de segurança, privacidade e operação.
