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

AUTHENTICATION_BACKENDS = (
    # 'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
)

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'APP': {
            'client_id': "client_id",
            'secret': "secret_key",
        },
        "SCOPE": [
            "profile",
            "email"
        ],
        "AUTH_PARAMS": {"access_type", "online"},
        "METHOD": "oauth2",
        "VERIFIED_EMAIL": True
    }
}

AUTH_USER_MODEL = "students.Students"

SOCIALACCOUNT_LOGIN_ON_GET = True
LOGIN_REDIRECT_URL = "success"
