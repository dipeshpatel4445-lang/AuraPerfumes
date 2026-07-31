from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-aura-perfumes-luxury-secret-key-change-in-prod'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    # Admin Theme (સૌથી ઉપર જ હોવું જોઈએ)
    'jazzmin',
    
    # Django Default Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Custom Apps
    'products',
    'cart',
    'accounts',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'aura_perfumes.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

WSGI_APPLICATION = 'aura_perfumes.wsgi.application'


# Database
# https://docs.djangoproject.com/en/stable/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/stable/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/stable/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/stable/howto/static-files/

STATIC_URL = 'static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]
# Static files collect કરવા માટે STATIC_ROOT ઉમેર્યું છે (Layout એલાઈન કરવા માટે)
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media files (Product Images)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# --- JAZZMIN CLEAN & STABLE CONFIGURATION ---
JAZZMIN_SETTINGS = {
    # Header & Titles
    "site_title": "Aura Perfumes Admin",
    "site_header": "Aura Perfumes",
    "site_brand": "Aura Perfumes Panel",
    "welcome_sign": "Welcome to Aura Perfumes Dashboard",
    
    # UI Customizer બંધ રાખ્યું છે જેથી લેઆઉટ તૂટે નહીં
    "show_ui_builder": False,
    "changeform_format": "single",  # Tab ના લીધે લાઈઆઉટ તૂટતું હતું એટલે સિમ્પલ રાખ્યું છે
    
    # Top Bar Links
    "topmenu_links": [
        {"name": "Home", "url": "admin:index"},
        {"name": "View Site", "url": "/"},
    ],
    
    # Sidebar Customization
    "show_sidebar": True,
    "navigation_expanded": True,
}

# --- JAZZMIN PERFECT VISIBILITY THEME SETTINGS ---
JAZZMIN_UI_TWEAKS = {
    "navbar": "navbar-dark bg-dark",          # ઉપરનો બાર ડાર્ક
    "sidebar": "sidebar-dark-primary",        # ડાબી બાજુનું મેનૂ ડાર્ક
    "theme": "default",                       # મુખ્ય કન્ટેન્ટ માટે એકદમ ક્લિયર લાઈટ મોડ
    "dark_mode_theme": None,
    "body_small_text": False,
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    }
}