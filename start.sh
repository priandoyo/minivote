#!/usr/bin/env bash
set -o errexit

python manage.py migrate

exec gunicorn minivote.wsgi:application --bind 0.0.0.0:$PORT
