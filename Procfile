release: python manage.py migrate --noinput
web: gunicorn rdie.wsgi --bind 0.0.0.0:$PORT --log-file - --workers 2
