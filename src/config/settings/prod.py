from .base import *
import os


DEBUG=False
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"


# Optional but recommended for caching/compressed assets
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

POSTGRES_DB=os.getenv("POSTGRES_DB","helpdesk")
POSTGRES_USER=os.getenv("POSTGRES_USER","helpdesk")
POSTGRES_PASSWORD=os.getenv("POSTGRES_PASSWORD","helpdesk")
POSTGRES_HOST=os.getenv("POSTGRES_HOST","db")
POSTGRES_PORT=os.getenv("POSTGRES_PORT","5432")
DATABASES={"default":{
  "ENGINE":"django.db.backends.postgresql",
  "NAME":POSTGRES_DB,"USER":POSTGRES_USER,"PASSWORD":POSTGRES_PASSWORD,"HOST":POSTGRES_HOST,"PORT":POSTGRES_PORT,
}}
INSTALLED_APPS=["whitenoise.runserver_nostatic"]+INSTALLED_APPS
MIDDLEWARE=["whitenoise.middleware.WhiteNoiseMiddleware"]+MIDDLEWARE
STATICFILES_STORAGE="whitenoise.storage.CompressedManifestStaticFilesStorage"
