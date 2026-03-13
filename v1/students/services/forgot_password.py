import ssl
import string
import secrets
import smtplib
import datetime
import requests

from django.core.cache import cache
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from core import settings
from core.utils.content import FORGOT_PASSWORD, LOGIN_AND_PASSWORD
from core.conf.email import SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD
from v1.students.services.send_code import get_sms_token


def random_part_function():
    aplhabet = string.ascii_letters + string.digits

    return "".join(secrets.choice(aplhabet) for _ in range(40))


def generate_key():

    time_part = datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    return f"{time_part}{random_part_function()}"


def forgot_password_for_phone_number(student):
    key = random_part_function()
    context = LOGIN_AND_PASSWORD.get(student.language)
    message = context.replace("_login", student.phone_number).replace("_password", key)

    # TODO country va send api localni global qilish kere togirlash kere
    try:
        send_sms_api = settings.SMS_SEND_API_LOCAL

        while not settings.SMS_TOKEN:
            get_sms_token()

        headers = {
            "Authorization": "Bearer " + settings.SMS_TOKEN
        }
        try:
            send_data = {
                "mobile_phone": student.phone_number,
                "message": message,
                "country_code": "UZ",
                "callback": "",
                "unicode": "0",
            }
            response = requests.post(
                send_sms_api,
                data=send_data,
                headers=headers
            )
            print(response)
        except Exception as e:
            print(e)
    except Exception as e:
        print(e)

    student.set_password(key)
    student.save()
    print(key)
    return


def forgot_password_for_email(student):
    key = generate_key()
    data = {"student_uuid": student.uuid}
    try:
        to_email = student.email
        lang = student.language
        time = 2

        smtp = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        smtp.starttls()
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        smtp.login(SMTP_USERNAME, SMTP_PASSWORD)
        reset_link = f"http://192.168.1.140:5173/auth/reset-password?key={key}"
        forgot_password_content = FORGOT_PASSWORD.get(lang)

        msg = MIMEMultipart()

        msg['From'] = SMTP_USERNAME
        msg['To'] = to_email
        msg['Subject'] = forgot_password_content.get("subject")

        message_text = forgot_password_content.get("message").replace("reset_link", reset_link
                                                                      ).replace("_minutes", str(time))

        msg.attach(MIMEText(message_text, "plain"))

        try:
            smtp.sendmail(SMTP_USERNAME, to_email, msg.as_string())
        except Exception as error:
            print("send_code_for_email function error: ", error)

        smtp.quit()
    except Exception as e:
        print(e)
    cache.set(key, data, 120)
    print(key)

    return
