# workpulse_conf_django/settings.py

from pathlib import Path
import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# ───────────────────────────────────────────────────────────────────────────────
# Segurança/Debug
# ───────────────────────────────────────────────────────────────────────────────
# aceita DJANGO_SECRET_KEY ou SECRET_KEY; define default seguro p/ dev
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY") or os.getenv("SECRET_KEY") or "change_me"

# aceita 1/true/yes/on
DEBUG = (os.getenv("DJANGO_DEBUG") or os.getenv("DEBUG") or "0").lower() in ("1", "true", "yes", "on")

# Suporta lista separada por vírgula; remove espaços
ALLOWED_HOSTS = [h.strip() for h in (os.getenv("ALLOWED_HOSTS") or "*").split(",")]

# ───────────────────────────────────────────────────────────────────────────────
# Aplicativos instalados
# ───────────────────────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    # Django core
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Terceiros
    "corsheaders",
    "rest_framework",
    "rest_framework.authtoken",
    "rest_framework_simplejwt",
    "drf_spectacular",

    # Seu app
    "app",  # ⇦ se seu app tiver outro nome, troque aqui
]

# ───────────────────────────────────────────────────────────────────────────────
# Middlewares
# ───────────────────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",  # mantenha no topo
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ───────────────────────────────────────────────────────────────────────────────
# URLs / WSGI / Templates
# ───────────────────────────────────────────────────────────────────────────────
ROOT_URLCONF = "workpulse_conf_django.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "workpulse_conf_django.wsgi.application"

# ───────────────────────────────────────────────────────────────────────────────
# DRF / JWT / Schema
# ───────────────────────────────────────────────────────────────────────────────
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_AUTHENTICATION_CLASSES": [
        # JWT primeiro (stateless)
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        # Sessão e Token (úteis no admin ou dev)
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.TokenAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",  # em produção, troque para IsAuthenticated
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=12),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
}

SPECTACULAR_SETTINGS = {
    "TITLE": "WorkPulse API",
    "DESCRIPTION": "API de pesquisas de clima/engajamento",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}

# ───────────────────────────────────────────────────────────────────────────────
# Banco de dados (SQLite por padrão)
# ───────────────────────────────────────────────────────────────────────────────
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db_dev.sqlite3",  # troquei o nome
    }
}

# ───────────────────────────────────────────────────────────────────────────────
# I18N / TZ
# ───────────────────────────────────────────────────────────────────────────────
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

# ───────────────────────────────────────────────────────────────────────────────
# Arquivos estáticos
# ───────────────────────────────────────────────────────────────────────────────
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
# Se tiver assets locais de dev, descomente:
# STATICFILES_DIRS = [BASE_DIR / "static"]

# ───────────────────────────────────────────────────────────────────────────────
# CORS / CSRF
# ───────────────────────────────────────────────────────────────────────────────
CORS_ALLOW_ALL_ORIGINS = (os.getenv("CORS_ALLOW_ALL_ORIGINS") or "1") in ("1", "true", "yes", "on")

# Se quiser restringir, defina CORS_ALLOWED_ORIGINS="http://localhost:3000,https://seu-front.com"
if not CORS_ALLOW_ALL_ORIGINS:
    CORS_ALLOWED_ORIGINS = [
        o.strip()
        for o in (os.getenv("CORS_ALLOWED_ORIGINS") or "").split(",")
        if o.strip()
    ]

# CSRF (útil se tiver painel/admin acessado de domínios específicos)
CSRF_TRUSTED_ORIGINS = [
    o.strip()
    for o in (os.getenv("CSRF_TRUSTED_ORIGINS") or "").split(",")
    if o.strip()
]

# ───────────────────────────────────────────────────────────────────────────────
# Campo auto id padrão
# ───────────────────────────────────────────────────────────────────────────────
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
