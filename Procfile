release: python manage.py migrate --noinput && python manage.py ensure_admin
web: python manage.py migrate --noinput && python manage.py ensure_admin && gunicorn company_ci.wsgi --log-file -
