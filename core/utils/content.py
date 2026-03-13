EMAIL_CONTENT = {
    "UZ": {
        "subject": "Login uchun tasdiqlash kodi",
        "message": """
Assalomu alaykum,

Sizning akkauntingizga kirish uchun tasdiqlash kodi so‘raldi.

Tasdiqlash kodi: sms_code

Kod expire_minutes daqiqa davomida amal qiladi.

Agar siz bu so‘rovni yubormagan bo‘lsangiz, ushbu xabarni e’tiborsiz qoldiring.

Hurmat bilan,
Qo‘llab-quvvatlash xizmati
"""
    },
    "RU": {
        "subject": "Код подтверждения для входа",
        "message": """
Здравствуйте,

Для входа в ваш аккаунт был запрошен код подтверждения.

Код подтверждения: sms_code

Код действителен в течение expire_minutes минут.

Если вы не запрашивали этот код, просто проигнорируйте это письмо.

С уважением,
Служба поддержки
"""
    },
    "EN": {
        "subject": "Login Verification Code",
        "message": """
Hello,

A verification code was requested to log in to your account.

Verification code: sms_code

The code is valid for expire_minutes minutes.

If you did not request this code, please ignore this email.

Best regards,
Support Team
"""
    },
}

FORGOT_PASSWORD = {
    "UZ": {
        "subject": "Parolni tiklash so‘rovi",
        "message": f"""🔐 Parolni tiklash so‘rovi qabul qilindi.

Parolingizni o‘zgartirish uchun quyidagi havolaga o‘ting:

👉 reset_link

⚠️ Agar bu so‘rovni siz yubormagan bo‘lsangiz, ushbu xabarni e’tiborsiz qoldiring.

Havola xavfsizlik sababli _minutes daqiqadan keyin amal qilish muddatini tugatadi.
"""},
    "RU": {
        "subject": "Запрос на сброс пароля",
        "message": f"""🔐 Запрос на восстановление пароля получен.

Чтобы изменить пароль, перейдите по следующей ссылке:

👉 reset_link

⚠️ Если вы не отправляли этот запрос, просто проигнорируйте сообщение.

Ссылка действительна в течение _minutes минут.
"""},
    "EN": {
        "subject": "Password Reset Request",
        "message": f"""🔐 Password reset request received.

To change your password, please follow the link below:

👉 reset_link

⚠️ If you did not request this, please ignore this message.

This link will expire in _minutes minutes for security reasons.
"""},
}

LOGIN_AND_PASSWORD = {
    "UZ": """Diqqat, Docere tizimidagi login va parolni hech kimga bermang!
Login: _login
Parol: _password
    """,
    "RU": """Внимание, не сообщайте никому логин и пароль от системы Docere!
Логин: _login
Пароль: _password
    """,
    "EN": """Attention, do not share your Docere system login and password with anyone!
Login: _login
Password: _password
    """,
}
