#!/usr/bin/env bash
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput || true

# dev: runserver; em produção troque por gunicorn
python manage.py runserver 0.0.0.0:8000
