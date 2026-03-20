from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-insecure-change-me")
DEBUG = os.getenv("DJANGO_DEBUG", "0") == "1"
ALLOWED_HOSTS = [h.strip() for h in os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1, 0.0.0.0").split(",") if h.strip()]

INSTALLED_APPS = [
  "django.contrib.admin","django.contrib.auth","django.contrib.contenttypes","django.contrib.sessions",
  "django.contrib.messages","django.contrib.staticfiles",
  "rest_framework","django_filters",
  "apps.common","apps.orgs","apps.tickets","apps.attachments","apps.reports","apps.kb","apps.notifications","apps.auditlog",
]

MIDDLEWARE = [
  "django.middleware.security.SecurityMiddleware",
  "django.contrib.sessions.middleware.SessionMiddleware",
  "django.middleware.common.CommonMiddleware",
  "django.middleware.csrf.CsrfViewMiddleware",
  "django.contrib.auth.middleware.AuthenticationMiddleware",
  "django.contrib.messages.middleware.MessageMiddleware",
  "django.middleware.clickjacking.XFrameOptionsMiddleware",
  "apps.common.middleware.RequestIdMiddleware",
  "apps.common.middleware.OrgResolverMiddleware",
  "django.middleware.security.SecurityMiddleware",
  "whitenoise.middleware.WhiteNoiseMiddleware",
]

ROOT_URLCONF="config.urls"
TEMPLATES=[{
  "BACKEND":"django.template.backends.django.DjangoTemplates",
  "DIRS":[BASE_DIR/"templates"],
  "APP_DIRS":True,
  "OPTIONS":{"context_processors":[
    "django.template.context_processors.debug","django.template.context_processors.request",
    "django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages",
  ]},
}]
WSGI_APPLICATION="config.wsgi.application"
ASGI_APPLICATION="config.asgi.application"

DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":BASE_DIR/"db.sqlite3"}}

AUTH_PASSWORD_VALIDATORS=[
  {"NAME":"django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
  {"NAME":"django.contrib.auth.password_validation.MinimumLengthValidator"},
  {"NAME":"django.contrib.auth.password_validation.CommonPasswordValidator"},
  {"NAME":"django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE="en-us"
TIME_ZONE="America/New_York"
USE_I18N=True
USE_TZ=True
STATIC_URL="static/"
STATIC_ROOT=BASE_DIR/"staticfiles"
DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"

REST_FRAMEWORK={"DEFAULT_FILTER_BACKENDS":["django_filters.rest_framework.DjangoFilterBackend"]}

REDIS_URL=os.getenv("REDIS_URL","redis://localhost:6379/0")
CELERY_BROKER_URL=os.getenv("CELERY_BROKER_URL",REDIS_URL)
CELERY_RESULT_BACKEND=os.getenv("CELERY_RESULT_BACKEND",REDIS_URL)
