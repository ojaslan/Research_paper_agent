from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "dev-key"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# ========================
# INSTALLED APPS (MINIMAL)
# ========================
INSTALLED_APPS = [
    "corsheaders",
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",

    "rest_framework",
    "agent_app",
]

# ========================
# MIDDLEWARE (MINIMAL)
# ========================
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

CORS_ALLOW_ALL_ORIGINS = True

REST_FRAMEWORK = {
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [],
    'DEFAULT_PERMISSION_CLASSES': [],
    'UNAUTHENTICATED_USER': None,
}

# ========================
# URLS
# ========================
ROOT_URLCONF = "core.urls"

# ========================
# NO DATABASE NEEDED
# ========================
DATABASES = {}

# ========================
# STATIC FILES
# ========================
STATIC_URL = "static/"

# ========================
# NO TEMPLATES NEEDED
# ========================
TEMPLATES = []

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
