import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "workpulse_conf_django.settings")

application = get_wsgi_application()
