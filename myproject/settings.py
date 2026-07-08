"""
Django settings for the Job Board & ATS project.
Configured to run locally with DEBUG=True and deploy cleanly on
Render's free tier (512MB RAM, ephemeral disk) with DEBUG=False.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# --- Core security settings -------------------------------------------------
# Locally this falls back to an insecure dev key. On Render, set SECRET_KEY
# as an environment variable in the dashboard (or via render.yaml generateValue).
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-jobboard-dev-key-change-me')

# Render sets the RENDER env var automatically in its build/runtime environment.
# We use it to flip DEBUG off in production without touching this file.
IS_ON_RENDER = os.environ.get('RENDER', 'False') == 'True'
DEBUG = not IS_ON_RENDER

ALLOWED_HOSTS = ['*']  # Simplified for the demo/capstone; scope this down for real production use.
CSRF_TRUSTED_ORIGINS = ['https://*.onrender.com']

# --- Applications ------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'jobs',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Right after SecurityMiddleware
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# --- Database (SQLite) -------------------------------------------------------
# NOTE: Render's free-tier filesystem is EPHEMERAL. SQLite works fine for a
# demo/capstone, but the database resets on every deploy/restart. See the
# deployment guide section on this limitation and how create_superuser.py
# works around it for the admin account specifically.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# --- Password validation ------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --- Internationalization ------------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# --- Static files (WhiteNoise: zero extra memory bloat, no separate CDN needed) ---
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'jobs' / 'static']
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Auth redirects ------------------------------------------------------------
LOGIN_URL = '/admin/login/'
LOGIN_REDIRECT_URL = '/dashboard/'