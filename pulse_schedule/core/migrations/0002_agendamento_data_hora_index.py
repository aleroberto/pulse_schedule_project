from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="agendamento",
            name="data_hora",
            field=models.DateTimeField(db_index=True),
        ),
    ]
