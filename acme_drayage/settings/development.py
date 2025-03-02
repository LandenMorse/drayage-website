# settings/development.py

from .base import *

DEBUG = True
SECRET_KEY = 'django-insecure-placeholder'
ROBOTS_TXT = os.path.join(BASE_DIR, 'static/seo/robots.txt')

ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'example.com', 'www.example.com']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Static and media files
STATIC_URL = '/static/'
STATICFILES_DIRS = (BASE_DIR / 'static',)

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
