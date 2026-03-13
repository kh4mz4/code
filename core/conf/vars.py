from .paths import *


SECRET_KEY = ENV.get("SECRET_KEY")

DEBUG = ENV.get("DEBUG", False)

ALLOWED_HOSTS = ENV.get("ALLOWED_HOST", ["*"])


ROOT_URLCONF = 'core.urls'

CURRENT_URL = 'https://api.docere.uz'

WSGI_APPLICATION = 'core.wsgi.application'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

SITE_ID = 1

REST_USE_JWT = True

SMS_TOKEN = ""
SMS_PASSWORD = ENV.get("SMS_PASSWORD", "password")
SMS_EMAIL = ENV.get("SMS_EMAIL", "exceple@gmail.com")

SMS_LOGIN_API = ENV.get("SMS_LOGIN_API", "https://notify.eskiz.uz/api/auth/login")
SMS_SEND_API_LOCAL = ENV.get("SMS_SEND_API", "https://notify.eskiz.uz/api/message/sms/send")
SMS_SEND_API_GLOBAL = ENV.get("SMS_SEND_API_GLOBAL", "https://notify.eskiz.uz/api/message/sms/send-global")

PAYME = {
    "service_id": ENV.get("PAYME_SERVICE_ID", None),
    "key": ENV.get("PAYME_TEST_KEY", None),
    "url": ENV.get("PAYME_URL", None),
    "call_back_url": ENV.get("PAYME_CALL_BACK_URL", "https://8d9c-84-54-117-246.ngrok-free.app/api/v1/payme/merchant/"),
    "account": ENV.get("PAYME_ACCOUNT", None),
}

CLICK = {
    "service_id": ENV.get("CLICK_SERVICE_ID", None),
    "merchant_id": ENV.get("CLICK_MERCHANT_ID", None),
    "secret_key": ENV.get("CLICK_SECRET_KEY", None),
    "merchant_user_id": ENV.get("CLICK_MERCHANT_USER_ID", None),
    "return_url": ENV.get("CLICK_RETURN_URL", None),
}

UZUM = {
    "service_id": ENV.get("UZUM_SERVICE_ID", None),
    "key": ENV.get("UZUM_KEY", None),
}
