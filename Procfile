release: python manage.py migrate --noinput && python manage.py ensure_admin
web: gunicorn company_ci.wsgi --log-file -
