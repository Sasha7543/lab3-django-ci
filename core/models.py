from django.db import models
from django.urls import reverse


class Service(models.Model):
    title = models.CharField("Назва послуги", max_length=120)
    slug = models.SlugField("URL-адреса", unique=True)
    short_description = models.CharField("Короткий опис", max_length=220)
    description = models.TextField("Повний опис")
    price_from = models.PositiveIntegerField("Ціна від, грн", default=0)
    is_featured = models.BooleanField("Показувати на головній", default=False)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "Послуга"
        verbose_name_plural = "Послуги"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("service_detail", kwargs={"slug": self.slug})


class Client(models.Model):
    name = models.CharField("Контактна особа", max_length=120)
    company = models.CharField("Компанія", max_length=140)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=30, blank=True)
    notes = models.TextField("Нотатки", blank=True)
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        ordering = ["company"]
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"

    def __str__(self):
        return f"{self.company} - {self.name}"


class ProjectCase(models.Model):
    title = models.CharField("Назва кейсу", max_length=140)
    client_name = models.CharField("Клієнт", max_length=140)
    industry = models.CharField("Галузь", max_length=100)
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Послуга",
    )
    result = models.TextField("Результат")
    published = models.BooleanField("Опубліковано", default=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "Кейс"
        verbose_name_plural = "Кейси"

    def __str__(self):
        return self.title


class LeadRequest(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Нова"
        IN_PROGRESS = "in_progress", "В роботі"
        WON = "won", "Успішна"
        LOST = "lost", "Втрачена"

    full_name = models.CharField("Ім'я", max_length=120)
    company = models.CharField("Компанія", max_length=140)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=30, blank=True)
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Послуга",
    )
    message = models.TextField("Повідомлення")
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return f"{self.company} - {self.full_name}"
