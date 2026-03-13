from rest_framework.exceptions import APIException


class CourseCategoryIdDoesNotExistException(APIException):
    status_code = 400

    def __init__(self, ids):
        self.detail = {"msg": {
                    "uz": f"Quyidagi category IDlar topilmadi: {ids}",
                    "ru": f"Следующие ID категорий не найдены: {ids}",
                    "en": f"The following category IDs were not found: {ids}",
                }
        }


class CourseTagIdDoesNotExistException(APIException):
    status_code = 400

    def __init__(self, ids):
        self.detail = {"msg": {
                    "uz": f"Quyidagi tag IDlar topilmadi: {ids}",
                    "ru": f"Следующие ID tag не найдены: {ids}",
                    "en": f"The following tag IDs were not found: {ids}",
                }
        }


class CategoriesDoesNotGiveException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                  "uz": "Categories berilmagan",
                  "ru": "Categories не переданы",
                  "en": "Categories were not provided"
                }
        }


class TegDoesNotGiveException(APIException):
    status_code = 400

    def __init__(self):
        self.detail = {
            "msg": {
                  "uz": "Categories berilmagan",
                  "ru": "Categories не переданы",
                  "en": "Categories were not provided"
                }
        }
