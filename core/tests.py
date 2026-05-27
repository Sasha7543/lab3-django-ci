from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import LeadRequestForm
from .models import LeadRequest, ProjectCase, Service


class CompanySiteTests(TestCase):
    def setUp(self):
        self.service, _ = Service.objects.get_or_create(
            slug="test-crm-implementation",
            defaults={
                "title": "Тестове CRM впровадження",
                "short_description": "Налаштування клієнтських процесів.",
                "description": "Проєктування та запуск CRM для відділу продажів.",
                "price_from": 25000,
                "is_featured": True,
            },
        )
        ProjectCase.objects.create(
            title="Автоматизація продажів",
            client_name="Delta Trade",
            industry="Дистрибуція",
            service=self.service,
            result="Час обробки заявки зменшено на 35%.",
        )

    def test_home_page_is_available(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "NovaTech Solutions")
        self.assertContains(response, self.service.title)

    def test_service_detail_page_is_available(self):
        response = self.client.get(self.service.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Проєктування та запуск CRM")

    def test_contact_form_creates_lead_request(self):
        response = self.client.post(
            reverse("contact"),
            {
                "full_name": "Олена Коваль",
                "company": "Koval Logistics",
                "email": "olena@example.com",
                "phone": "+380501112233",
                "service": self.service.id,
                "message": "Потрібна консультація щодо CRM.",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(LeadRequest.objects.count(), 1)
        self.assertContains(response, "Заявку отримано")

    def test_contact_form_validates_required_fields(self):
        form = LeadRequestForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("full_name", form.errors)
        self.assertIn("email", form.errors)

    def test_crm_dashboard_requires_login(self):
        response = self.client.get(reverse("crm_dashboard"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_authenticated_user_can_open_crm_dashboard(self):
        User.objects.create_user(username="manager", password="strong-password")
        LeadRequest.objects.create(
            full_name="Ігор Мельник",
            company="Melnix",
            email="igor@example.com",
            service=self.service,
            message="Хочу оцінити проєкт.",
        )
        self.client.login(username="manager", password="strong-password")

        response = self.client.get(reverse("crm_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CRM")
        self.assertContains(response, "Melnix")
