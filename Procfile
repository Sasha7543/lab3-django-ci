release: python manage.py migrate --noinput
web: python manage.py migrate --noinput && gunicorn company_ci.wsgi --log-file -
