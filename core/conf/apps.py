INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

LOCAL_APPS = [
    "shared",
    "students",
    "staffs",
    "transactions",
    "directory",
    "courses",
    "support",
]


INSTALLED_LIBRARY_APPS = [
    "drf_yasg",
    "corsheaders",
    'debug_toolbar',
    "rest_framework",
    'rest_framework.authtoken',
    "rest_framework.authentication",

    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
]

INSTALLED_APPS += INSTALLED_LIBRARY_APPS + LOCAL_APPS
