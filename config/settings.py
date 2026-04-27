"""
settings.py — Django project configuration file.

This file contains all the settings for our Django project.
Think of it like the "control panel" of your web app.
"""

# ─────────────────────────────────────────────
# IMPORTS
# All imports go at the very top of the file
# ─────────────────────────────────────────────
import os
from pathlib import Path
from decouple import config   # reads values from our .env file


# ─────────────────────────────────────────────
# BASE DIRECTORY
# This gives us the root path of our project.
# We use it to build paths to other files.
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent


# ─────────────────────────────────────────────
# SECURITY SETTINGS
# These are loaded from the .env file so they
# stay private and are NOT hard-coded here.
# ─────────────────────────────────────────────

# A long random string used for security. Keep it SECRET!
SECRET_KEY = config('SECRET_KEY')

# Set DEBUG=True during development, False in production
DEBUG = config('DEBUG', cast=bool)

# List of domain names this app is allowed to run on.
# During development, an empty list is fine.
# In production, add your domain: ['yourdomain.com']
ALLOWED_HOSTS = []


# ─────────────────────────────────────────────
# INSTALLED APPS
# These are all the "apps" our project uses.
# Django apps are like plug-in modules.
# ─────────────────────────────────────────────
INSTALLED_APPS = [
    # Built-in Django apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party apps
    'rest_framework',   # Django REST framework (for API support)

    # Our own apps
    'accounts',         # Handles user signup, login, logout
    'notes',            # Handles creating, editing, deleting notes
]


# ─────────────────────────────────────────────
# MIDDLEWARE
# Middleware are layers that process every request
# and response. Think of them as security guards.
# ─────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ─────────────────────────────────────────────
# URL CONFIGURATION
# Tells Django which file to look at for URLs.
# ─────────────────────────────────────────────
ROOT_URLCONF = 'config.urls'


# ─────────────────────────────────────────────
# TEMPLATES
# Tells Django where to find our HTML files.
# ─────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # Look for HTML templates inside the /templates folder
        'DIRS': [os.path.join(BASE_DIR, 'templates')],

        # Also look inside each app's own templates folder
        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ─────────────────────────────────────────────
# WSGI APPLICATION
# The entry point for web servers (like Gunicorn).
# ─────────────────────────────────────────────
WSGI_APPLICATION = 'config.wsgi.application'


# ─────────────────────────────────────────────
# DATABASE CONFIGURATION
# We use PostgreSQL as our database.
# All sensitive info is loaded from .env file.
# ─────────────────────────────────────────────
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # Use PostgreSQL
        'NAME':     config('DB_NAME'),              # Database name
        'USER':     config('DB_USER'),              # Database username
        'PASSWORD': config('DB_PASSWORD'),          # Database password
        'HOST':     config('DB_HOST'),              # Server (localhost for local)
        'PORT':     config('DB_PORT'),              # Default PostgreSQL port: 5432
    }
}


# ─────────────────────────────────────────────
# PASSWORD VALIDATION
# Rules that check if a user's password is strong enough.
# ─────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {
        # Password must not be too similar to the username
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Password must be at least 8 characters long
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Password must not be a commonly used password
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Password must not be entirely numeric
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ─────────────────────────────────────────────
# INTERNATIONALIZATION
# Language and timezone settings.
# ─────────────────────────────────────────────
LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True    # Enable translations

USE_TZ = True      # Use timezone-aware datetimes


# ─────────────────────────────────────────────
# STATIC FILES
# CSS, JavaScript, and images live here.
# ─────────────────────────────────────────────
STATIC_URL = 'static/'

# Extra folders where Django will look for static files
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]


# ─────────────────────────────────────────────
# DEFAULT PRIMARY KEY TYPE
# Tells Django what type of ID to use for database models.
# BigAutoField means: auto-incrementing large integer.
# ─────────────────────────────────────────────
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ─────────────────────────────────────────────
# AUTHENTICATION REDIRECTS
# Where to go after login / logout.
# ─────────────────────────────────────────────
LOGIN_REDIRECT_URL  = 'dashboard'   # After successful login → dashboard
LOGOUT_REDIRECT_URL = 'login'       # After logout → login page
LOGIN_URL           = 'login'       # If not logged in → send to login page