from rest_framework.exceptions import APIException


class CourseDoesNotExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Berilgan ID bo‘yicha kurs topilmadi",
                    "ru": "Курс с указанным ID не найден",
                    "en": "Course with the specified ID was not found"
                }

        }


class LearningOutcomeDoesNotExistException(APIException):
    status_code = 401

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "O‘rganiladigan natija topilmadi",
                    "ru": "Элемент результата обучения не найден",
                    "en": "Learning outcome was not found"
                }

        }


class StudentPhoneNumberExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Bu telefon raqami avval ro‘yxatdan o‘tgan",
                    "ru": "Этот номер телефона уже зарегистрирован",
                    "en": "This phone number is already registered"
                }

        }


class StudentEmailExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Bu email avval ro‘yxatdan o‘tgan",
                    "ru": "Этот email уже зарегистрирован",
                    "en": "This email is already registered"
                }

        }


class StudentPhoneExistException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Bu raqam allaqachon ro‘yxatdan o‘tgan",
                    "ru": "Этот номер уже зарегистрирован",
                    "en": "This number is already registered"
                }
        }
