# Generated for laboratory work 3.

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Service",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120, verbose_name="Назва послуги")),
                ("slug", models.SlugField(unique=True, verbose_name="URL-адреса")),
                ("short_description", models.CharField(max_length=220, verbose_name="Короткий опис")),
                ("description", models.TextField(verbose_name="Повний опис")),
                ("price_from", models.PositiveIntegerField(default=0, verbose_name="Ціна від, грн")),
                ("is_featured", models.BooleanField(default=False, verbose_name="Показувати на головній")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
            ],
            options={
                "verbose_name": "Послуга",
                "verbose_name_plural": "Послуги",
                "ordering": ["order", "title"],
            },
        ),
        migrations.CreateModel(
            name="Client",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="Контактна особа")),
                ("company", models.CharField(max_length=140, verbose_name="Компанія")),
                ("email", models.EmailField(max_length=254, verbose_name="Email")),
                ("phone", models.CharField(blank=True, max_length=30, verbose_name="Телефон")),
                ("notes", models.TextField(blank=True, verbose_name="Нотатки")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Створено")),
            ],
            options={
                "verbose_name": "Клієнт",
                "verbose_name_plural": "Клієнти",
                "ordering": ["company"],
            },
        ),
        migrations.CreateModel(
            name="ProjectCase",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=140, verbose_name="Назва кейсу")),
                ("client_name", models.CharField(max_length=140, verbose_name="Клієнт")),
                ("industry", models.CharField(max_length=100, verbose_name="Галузь")),
                ("result", models.TextField(verbose_name="Результат")),
                ("published", models.BooleanField(default=True, verbose_name="Опубліковано")),
                (
                    "service",
                    models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="core.service", verbose_name="Послуга"),
                ),
            ],
            options={
                "verbose_name": "Кейс",
                "verbose_name_plural": "Кейси",
                "ordering": ["title"],
            },
        ),
        migrations.CreateModel(
            name="LeadRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120, verbose_name="Ім'я")),
                ("company", models.CharField(max_length=140, verbose_name="Компанія")),
                ("email", models.EmailField(max_length=254, verbose_name="Email")),
                ("phone", models.CharField(blank=True, max_length=30, verbose_name="Телефон")),
                ("message", models.TextField(verbose_name="Повідомлення")),
                (
                    "status",
                    models.CharField(choices=[("new", "Нова"), ("in_progress", "В роботі"), ("won", "Успішна"), ("lost", "Втрачена")], default="new", max_length=20, verbose_name="Статус"),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Створено")),
                (
                    "service",
                    models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="core.service", verbose_name="Послуга"),
                ),
            ],
            options={
                "verbose_name": "Заявка",
                "verbose_name_plural": "Заявки",
                "ordering": ["-created_at"],
            },
        ),
    ]
