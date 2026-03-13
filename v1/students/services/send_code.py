import ssl
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from core import settings
from core.conf.email import *
from core.utils.content import EMAIL_CONTENT


def send_code_for_email(to_email, lang, code, time):
    smtp = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    smtp.starttls()
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    smtp.login(SMTP_USERNAME, SMTP_PASSWORD)

    email_content = EMAIL_CONTENT.get(lang)

    msg = MIMEMultipart()

    msg['From'] = SMTP_USERNAME
    msg['To'] = to_email
    msg['Subject'] = email_content.get("subject")

    message_text = email_content.get("message").replace("sms_code", code).replace("expire_minutes", str(time))

    msg.attach(MIMEText(message_text, "plain"))

    try:
        smtp.sendmail(SMTP_USERNAME, to_email, msg.as_string())
    except Exception as error:
        print("send_code_for_email function error: ", error)

    smtp.quit()
    return


def get_sms_token():
    login_api = settings.SMS_LOGIN_API

    data = {"email": settings.SMS_EMAIL, "password": settings.SMS_PASSWORD}

    try:
        response = requests.post(
            login_api,
            data=data
        )
    except Exception as e:
        print(e)
    else:
        if response.status_code == 200:
            token = response.json()['data']['token']
            settings.SMS_TOKEN = token
        else:
            return False


def send_code_for_phone_number(phone_number, lang: str, code, time):

    while not settings.SMS_TOKEN:
        get_sms_token()

    send_sms_api = settings.SMS_SEND_API_LOCAL

    headers = {
        "Authorization": "Bearer " + settings.SMS_TOKEN,
    }

    template = {
        "uz": f"DOCERE platformasiga kirish uchun tasdiqlash kodini kiriting. Kod: {code}",
        "ru": f"Введите код подтверждения для входа на платформу DOCERE. Код: {code}",
        "en": f"Enter the verification code to access the DOCERE platform. Code: {code}",
    }

    try:
        send_data = {
            "mobile_phone": phone_number,
            "message": template.get(lang.lower()),
            "from": "Docere Edu",
            # TODO create callback api
            "callback_url": f"{settings.CURRENT_URL}/api/v1/mailing/callback"
        }
        response = requests.post(
            send_sms_api,
            data=send_data,
            headers=headers
        )
        print(template.get(lang.lower()))
        print(response.status_code)
        print(response.json())
        return response
    except Exception as e:
        print(e)
        return None


def send_code_from_global_phone_number(phone_number, code, time, country_code):
    while not settings.SMS_TOKEN:
        get_sms_token()

    send_sms_api = settings.SMS_SEND_API_GLOBAL

    headers = {
        "Authorization": "Bearer " + settings.SMS_TOKEN
    }

    template = f"Your verification code is {code}. This code is valid for {time} minutes."

    try:
        send_data = {
            "mobile_phone": phone_number,
            "message": template,
            "country_code": country_code,
            "callback": "",
            "unicode": "0"
        }
        return requests.post(
            send_sms_api,
            data=send_data,
            headers=headers
        )
    except Exception as e:
        print(e)
        return None
