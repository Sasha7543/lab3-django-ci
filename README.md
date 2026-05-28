# Лабораторна робота №4: Неперервне розгортання на Heroku

Виконав: Sasha7543  
GitHub: https://github.com/Sasha7543

Лабораторна робота з теми розробки веб-застосунків із використанням принципів і інструментів Continuous Deployment.

Проєкт: сайт середньої компанії `NovaTech Solutions` із навігацією, каталогом послуг, кейсами, контактною формою та базовою CRM-системою для обробки клієнтських заявок.

## Можливості

- Django веб-застосунок зі сторінками: головна, послуги, кейси, контакти, CRM.
- Моделі для послуг, клієнтів, кейсів і заявок.
- Налаштована Django Admin-panel.
- Автоматичні тести для сторінок, форм, моделей і захищеного CRM-розділу.
- Dockerfile та docker-compose для контейнерного запуску.
- GitHub Actions workflow для CI/CD: завантаження коду, встановлення залежностей, запуск тестів, збірка, налаштування середовища та розгортання на Heroku.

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

## CI Pipeline лабораторної №3

Файл `.github/workflows/ci.yml` виконує такі етапи:

1. Checkout коду з GitHub.
2. Встановлення Python та залежностей.
3. Запуск тестів Django.
4. Збірка Docker-образу.
5. Запуск застосунку через Docker Compose.
6. Перевірка доступності тестового сервера.

## CD Pipeline лабораторної №4

Для лабораторної №4 проєкт розширено до CI/CD pipeline:

- `build` job встановлює залежності, запускає модульні тести та перевіряє production static build.
- `deploy` job запускається після успішного `build` і розгортає застосунок на Heroku.
- Для pull request передбачена можливість `merge-to-main` після успішних тестів, якщо PR має label `auto-merge`.

Основні файли лабораторної №4:

- `.github/workflows/cd-heroku.yml` - GitHub Actions workflow для build та deploy.
- `Procfile` - команди запуску Django-застосунку на Heroku.
- `.python-version` - версія Python для Heroku.
- `.env.example` - приклад змінних середовища.
- `requirements.txt` - залежності для Heroku: `gunicorn`, `whitenoise`, `dj-database-url`, `psycopg`.

## Налаштування Heroku

Створіть застосунок у Heroku Dashboard або через Heroku CLI:

```powershell
heroku create your-heroku-app-name
```

За потреби додайте Heroku Postgres:

```powershell
heroku addons:create heroku-postgresql:essential-0 --app your-heroku-app-name
```

У GitHub відкрийте:

```text
Settings -> Secrets and variables -> Actions -> New repository secret
```

Додайте secrets:

```text
HEROKU_API_KEY
HEROKU_APP_NAME
HEROKU_EMAIL
DJANGO_SECRET_KEY
```

Після додавання secrets кожен push у `main` запускає:

1. build;
2. модульні тести;
3. static build;
4. deploy на Heroku;
5. перевірку доступності розгорнутого сайту.

Якщо Heroku secrets ще не додані, workflow не падає: `build` проходить, а `deploy` коректно пропускається з поясненням. Після додавання secrets job `deploy` виконує реальне розгортання застосунку на Heroku.

## Посилання

- Репозиторій: https://github.com/Sasha7543/lab3-django-ci
- GitHub Actions: https://github.com/Sasha7543/lab3-django-ci/actions
