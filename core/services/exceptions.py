from rest_framework.exceptions import APIException


class StudentTokenHasNotID(APIException):
    status_code = 403

    def __init__(self):
        self.detail = {
            "msg": {
              "uz": "Ushbu amalni bajarish uchun sizda yetarli huquqlar mavjud emas",
              "ru": "У вас недостаточно прав для выполнения данного действия",
              "en": "You do not have sufficient permissions to perform this action"
            }
        }
