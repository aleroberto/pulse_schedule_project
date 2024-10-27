# Pulse Schedule

**Pulse Schedule** é um sistema de agendamento desenvolvido em Django que permite gerenciar seus agendamentos de maneira simples. O sistema oferece interface amigável para clientes agendarem horários, escolher os profissionais, além de integrações com o Google Calendar e envio de notificações via e-mail. 

## Recursos

- Formulário de agendamento intuitivo
- Página para cadastro dos serviços e nomes do profissionais com disponibilidade de agenda
- Cruação e geração de escala de trabalho usando 
- Integração com Google Calendar para sincronização de eventos
- Envio de e-mails de confirmação utilizando SendGrid
- Banco de dados MySQL para armazenamento de dados
- A validação de dados acontece do lado do servidor

## Tecnologias Utilizadas

- **Django**: Framework web Python.
- **MySQL**: SGDB.
- **Google Calendar API**: Usado para integração dos agendamentos.
- **SendGrid**: Para envio das notificações por e-mail.
- **HTML/CSS**: Para o frontend.

## Como Começar

### Pré-requisitos

Antes de começar, verifique se você possui:

- Python 3.x 
- pip 
- MySQL

### Instalação

1. Clone o repositório:

   ```bash
   git clone https://github.com/seuusuario/pulse_schedule.git
   cd pulse_schedule
  ```

## Recursos

- Formulário de agendamento intuitivo
- Integração com Google Calendar para sincronização de eventos
- Envio de e-mails de confirmação utilizando SendGrid
- Banco de dados MySQL para armazenamento de dados
- Validação de dados no lado do servidor

2. Crie um ambiente virtual:

   ```bash
   python -m venv venv
   ```

3. Ative o ambiente virtual:

   - **Windows**:

     ```bash
     venv\Scripts\activate
     ```

4. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

6. Crie e aplique as migrations:

   ```bash
   python manage.py migrate
   ```

7. Inicie o servidor de desenvolvimento:

   ```bash
   python manage.py runserver
   ```

8. Acesse o aplicativo em seu navegador: `http://127.0.0.1:8000/`

## Contribuição

Contribuições são bem-vindas, mas por favor, entre em contato antes de qualquer alteração. O uso não autorizado do código ou a reprodução do projeto não é permitido.

## Licença

Este projeto não está disponível para uso público ou cópia. Todos os direitos reservados a A&M Tech Solutions.

## Contato

Para dúvidas ou sugestões, entre em contato:

- Nome: Ale Roberto
- E-mail: alexandreroberto2@gmail.com
