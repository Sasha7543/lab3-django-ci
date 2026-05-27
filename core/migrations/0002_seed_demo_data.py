from django.db import migrations


def seed_demo_data(apps, schema_editor):
    Service = apps.get_model("core", "Service")
    ProjectCase = apps.get_model("core", "ProjectCase")
    Client = apps.get_model("core", "Client")

    crm = Service.objects.create(
        title="CRM впровадження",
        slug="crm-implementation",
        short_description="Аудит продажів, налаштування CRM та навчання менеджерів.",
        description="Команда аналізує процеси продажів, проєктує воронку, налаштовує CRM та допомагає відділу продажів працювати з клієнтами прозоро.",
        price_from=25000,
        is_featured=True,
        order=1,
    )
    analytics = Service.objects.create(
        title="Аналітичні панелі",
        slug="analytics-dashboards",
        short_description="BI-звіти для керівників, маркетингу та продажів.",
        description="Будуємо інтерактивні панелі з ключовими метриками, щоб компанія бачила продажі, завантаження команди і якість сервісу.",
        price_from=18000,
        is_featured=True,
        order=2,
    )
    support = Service.objects.create(
        title="Підтримка клієнтів",
        slug="customer-support",
        short_description="Сервіс-деск, база знань і контроль SLA.",
        description="Налаштовуємо систему звернень, базу знань та процеси реагування, щоб клієнти отримували швидкі відповіді.",
        price_from=15000,
        is_featured=True,
        order=3,
    )

    Client.objects.create(
        name="Марина Бойко",
        company="Delta Trade",
        email="marina@example.com",
        phone="+380671112233",
        notes="Постійний клієнт для CRM-супроводу.",
    )
    Client.objects.create(
        name="Андрій Сидоренко",
        company="Green Market",
        email="andriy@example.com",
        phone="+380502223344",
        notes="Потрібна аналітика для мережі магазинів.",
    )

    ProjectCase.objects.create(
        title="Автоматизація продажів Delta Trade",
        client_name="Delta Trade",
        industry="Дистрибуція",
        service=crm,
        result="Час обробки заявки зменшився на 35%, а менеджери отримали єдину базу клієнтів.",
    )
    ProjectCase.objects.create(
        title="BI-панель для Green Market",
        client_name="Green Market",
        industry="Ритейл",
        service=analytics,
        result="Керівники бачать продажі по регіонах щодня без ручних Excel-звітів.",
    )
    ProjectCase.objects.create(
        title="Сервіс-деск для ProService",
        client_name="ProService",
        industry="B2B-сервіс",
        service=support,
        result="Команда контролює SLA та швидше закриває повторні звернення клієнтів.",
    )


def remove_demo_data(apps, schema_editor):
    Service = apps.get_model("core", "Service")
    Client = apps.get_model("core", "Client")
    ProjectCase = apps.get_model("core", "ProjectCase")

    ProjectCase.objects.all().delete()
    Client.objects.all().delete()
    Service.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_demo_data, reverse_code=remove_demo_data),
    ]
