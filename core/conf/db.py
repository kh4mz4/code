from .paths import *


DATABASES = {
    'default':  {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': ENV.get('DATABASE_NAME', 'db'),
        'USER': ENV.get('DATABASE_USER', 'user'),
        'PASSWORD': ENV.get('DATABASE_PASSWORD', 'password'),
        'HOST': ENV.get('DATABASE_HOST', 'localhost'),
        'PORT': ENV.get('DATABASE_PORT', 5432),
        'CONN_MAX_AGE': 300,
    },
}
