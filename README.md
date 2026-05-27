# Lab 3: Django CI Pipeline

Стандартний рівень лабораторної роботи №3 з дисципліни неперервної інтеграції та розгортання ПЗ.

Проєкт: сайт середньої компанії `NovaTech Solutions` із навігацією, каталогом послуг, кейсами, контактною формою та базовою CRM-системою для обробки клієнтських заявок.

## Можливості

- Django веб-застосунок зі сторінками: головна, послуги, кейси, контакти, CRM.
- Моделі для послуг, клієнтів, кейсів і заявок.
- Налаштована Django Admin-panel.
- Автоматичні тести для сторінок, форм, моделей і захищеного CRM-розділу.
- Dockerfile та docker-compose для контейнерного запуску.
- GitHub Actions workflow для CI: завантаження коду, встановлення залежностей, запуск тестів, збірка Docker-образу, запуск контейнера і перевірка тестового сервера.

## Локальний запуск

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Сайт буде доступний за адресою `http://127.0.0.1:8000/`.

## Запуск тестів

```powershell
python manage.py test
```

## Запуск через Docker

```powershell
docker compose up --build
```

Після запуску застосунок буде доступний за адресою `http://127.0.0.1:8000/`.

## CI Pipeline

Файл `.github/workflows/ci.yml` виконує такі етапи:

1. Checkout коду з GitHub.
2. Встановлення Python та залежностей.
3. Запуск тестів Django.
4. Збірка Docker-образу.
5. Запуск застосунку через Docker Compose.
6. Перевірка доступності тестового сервера.
