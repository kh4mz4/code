from rest_framework.exceptions import APIException


class LoginValidationException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {"msg": {
                    "uz": "Bunday foydalanuvchi topilmadi",
                    "ru": "Такой пользователь не найден",
                    "en": "User not found"
                }
        }


class PasswordIncorrectException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {"msg": {
            "uz": "Parol noto‘g‘ri",
            "ru": "Неверный пароль",
            "en": "Incorrect password"
        }}


class LoginDoesNotExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {"msg": {
            "uz": "Login topilmadi",
            "ru": "Логин не найден",
            "en": "Login not found"
        }}


class StaffRoleNotAssignedException(APIException):
    status_code = 403

    def __init__(self):
        self.detail = {"msg": {
            "uz": "Xodim uchun rol belgilanmagan",
            "ru": "Роль для сотрудника не назначена",
            "en": "Role is not assigned to the staff member"
        }}


class StaffNotActiveException(APIException):
    status_code = 403

    def __init__(self):
        self.detail = {
            "msg": {
                        "uz": "Sizning accountingiz deaktiv qilingan, iltimos administratorlar bilan bog‘laning",
                        "ru": "Ваш аккаунт деактивирован, пожалуйста, свяжитесь с администраторами",
                        "en": "Your account has been deactivated. Please contact the administrators"
                    }
        }


class StaffExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                        "uz": "Sizning accountingiz deaktiv qilingan, iltimos administratorlar bilan bog‘laning",
                        "ru": "Ваш аккаунт деактивирован, пожалуйста, свяжитесь с администраторами",
                        "en": "Your account has been deactivated. Please contact the administrators"
                    }
        }


class AuthNotTeacherException(APIException):
    status_code = 403

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Sizning rolingiz o‘qituvchi. Admin sifatida kirish uchun,"
                          " iltimos, administrator bilan bog‘laning.",
                    "ru": "Ваша роль — преподаватель. Чтобы войти как администратор, пожалуйста,"
                          " свяжитесь с администратором.",
                    "en": "Your role is a teacher. To log in as an administrator,"
                          " please contact the administrator."
                }
            }


class AuthNotAdminException(APIException):
    status_code = 403

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Sizning rolingiz teacher emas",
                    "ru": "Ваша роль не является teacher",
                    "en": "Your role is not teacher"
                }
            }


class AuthException(APIException):
    status_code = 401

    def __init__(self, error):
        self.detail = {
            "msg": {
                "uz": "Xodim uchun rol belgilanmagan",
                "ru": "Роль для сотрудника не назначена",
                "en": "Role is not assigned to the staff member"
            },
            "error": f"{error}"
        }
