from core.services.base import BaseApiResponse


class ErrorResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = None


class CourseUUIDDoesNotGiven(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
          "uz": "Course UUID berilmagan",
          "ru": "UUID курса не передан",
          "en": "Course UUID was not provided"
        }


class TegDoesNotExistResponse(BaseApiResponse):
    status_code = 401
    success = False
    msg = {
      "uz": "Teg topilmadi",
      "ru": "Teg не найдена",
      "en": "Teg not found"
    }


class TegUUIDWasNotProvidedResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
          "uz": "teg UUID berilmadi",
          "ru": "teg UUID не передан",
          "en": "teg UUID was not provided"
        }


class CategoryDoesNotDeleteIsHaveCategoryResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
          "uz": "Bu categoryni o‘chirib bo‘lmaydi, chunki unga sub-categorylar bog‘langan."
                " Iltimos, avval ushbu categoryga bog‘langan sub-categorylarni boshqa categoryga o‘tkazing",
          "ru": "Невозможно удалить эту категорию, так как к ней привязаны подкатегории."
                " Пожалуйста, сначала перенесите связанные подкатегории в другую категорию",
          "en": "This category cannot be deleted because it has subcategories linked to it."
                " Please move the associated subcategories to another category first"
        }


class CategoryDoesNotDeleteCourseResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
          "uz": "Bu categoryni o‘chirib bo‘lmaydi, chunki unga course’lar bog‘langan."
                " Iltimos, avval ushbu categoryga bog‘langan course’larni boshqa categoryga o‘tkazing",
          "ru": "Невозможно удалить эту категорию, так как к ней привязаны курсы."
                " Пожалуйста, сначала перенесите связанные курсы в другую категорию",
          "en": "This category cannot be deleted because it has courses linked to it."
                " Please move the associated courses to another category first"
        }


class CategoryDoesNotExistResponse(BaseApiResponse):
    status_code = 401
    success = False
    msg = {
      "uz": "Category topilmadi",
      "ru": "Категория не найдена",
      "en": "Category not found"
    }


class CategoryUUIDWasNotProvidedResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
          "uz": "Category UUID berilmadi",
          "ru": "Category UUID не передан",
          "en": "Category UUID was not provided"
        }


class SuccessDeleteResponse(BaseApiResponse):
    status_code = 204
    success = True
    msg = None


class SuccessGetResponse(BaseApiResponse):
    status_code = 200
    success = True
    msg = None


class CourseDoesNotExistResponse(BaseApiResponse):
    status_code = 404
    success = False
    msg = {
            "uz": "Berilgan ID bo‘yicha kurs topilmadi",
            "ru": "Курс с указанным ID не найден",
            "en": "Course with the specified ID was not found"
        }


class NoTimeResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Tasdiqlash kodi muddati tugagan yoki mavjud emas",
        "ru": "Код подтверждения истёк или не существует",
        "en": "The verification code has expired or does not exist"
    }


class SuccessUpdateResponse(BaseApiResponse):
    status_code = 200
    success = True
    msg = {
        "uz": "Muvaffaqiyatli o‘zgartirildi",
        "ru": "Успешно изменено",
        "en": "Successfully updated"
    }


class LearningOutcomeDoesNotExistResponse(BaseApiResponse):
    status_code = 401
    success = False
    msg = {
        "uz": "O‘rganiladigan natija topilmadi",
        "ru": "Элемент результата обучения не найден",
        "en": "Learning outcome was not found"
    }


class SuccessCreatedResponse(BaseApiResponse):
    status_code = 201
    success = True
    msg = {
        "uz": "Muvaffaqiyatli yaratildi",
        "ru": "Успешно создано",
        "en": "Successfully created"
    }


class LoginSuccessResponse(BaseApiResponse):
    status_code = 200
    success = True
    msg = {
            "uz": "Muvaffaqiyatli login",
            "ru": "Успешный вход",
            "en": "Login successful",
        }


class OTPCodeHasBeenResponse(BaseApiResponse):
    status_code = 400
    success = True
    msg = {
        "uz": "Emailga OTP kod yuborildi, iltimos emailingizni tekshirib ko‘ring",
        "ru": "На email был отправлен OTP-код, пожалуйста, проверьте вашу почту",
        "en": "An OTP code has been sent to your email, please check your inbox"
    }


class SetOTPEmailSuccessResponse(BaseApiResponse):
    status_code = 200
    success = True
    msg = {
        "uz": "Emailga OTP kod yuborildi",
        "ru": "OTP-код отправлен на email",
        "en": "An OTP code has been sent to the email"
    }


class SetOTPPhoneNumberSuccessResponse(BaseApiResponse):
    status_code = 200
    success = True
    msg = {
        "uz": "Telefon raqamiga OTP kod yuborildi",
        "ru": "OTP-код отправлен на номер телефона",
        "en": "An OTP code has been sent to the phone number"
    }


class PhoneNumberIncorrectResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
            "uz": "Telefon raqam noto‘g‘ri",
            "ru": "Неверный номер телефона",
            "en": "Invalid phone number"
        }


class SMSHasAlreadyBeenSentResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Telefon raqamiga SMS allaqachon yuborilgan",
        "ru": "SMS уже отправлено на номер телефона",
        "en": "SMS has already been sent to the phone number"
    }


class CheckOTPDoesNotExistDataResponse(BaseApiResponse):
    status_code = 400
    success = True
    msg = {
        "uz": "Telefon raqamingizga SMS kod yuborilmadi",
        "ru": "На ваш номер телефона SMS-код не был отправлен",
        "en": "An SMS code was not sent to your phone number"
    }


class CheckOTPEmailDoesNotExistDataResponse(BaseApiResponse):
    status_code = 400
    success = True
    msg = {
        "uz": "Sizning emailingizga SMS kod yuborilmagan",
        "ru": "На ваш email SMS-код не был отправлен",
        "en": "An SMS code was not sent to your email"
    }


class CheckOTPCodeIncorrectResponse(BaseApiResponse):
    status_code = 400
    success = True
    msg = {
        "uz": "SMS kod noto‘g‘ri",
        "ru": "SMS-код неверный",
        "en": "Invalid SMS code"
    }


class StudentCreatedForEmailResponse(BaseApiResponse):
    status_code = 201
    success = True
    msg = {
        "uz": "Emailingiz ro‘yxatdan o‘tkazildi",
        "ru": "Ваш email был зарегистрирован",
        "en": "Your email has been registered"
    }


class StudentSmsCodeTimeOutResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Kodning amal qilish muddati tugadi",
        "ru": "Срок действия кода истёк",
        "en": "The code has expired"
    }


class StudentSmsCodeHaveTimeResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "OTP kodning amal qilish muddati tugamagan",
        "ru": "Срок действия OTP-кода ещё не истёк",
        "en": "The OTP code has not expired yet"
    }


class StudentLoginDoesNotExistResponse(BaseApiResponse):
    status_code = 404
    success = False
    msg = None


class StudentTooManyAttemptsResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Urinishlar soni juda ko‘p",
        "ru": "Количество попыток слишком большое",
        "en": "Too many attempts"
    }


class StudentCreatedForPhoneNumberResponse(BaseApiResponse):
    status_code = 201
    success = True
    msg = {
        "uz": "Telefon raqamingiz ro‘yxatdan o‘tkazildi",
        "ru": "Ваш номер телефона был зарегистрирован",
        "en": "Your phone number has been registered"
    }


class StudentPhoneNumberDoesNotExistResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Telefon raqam mavjud emas",
        "ru": "Номер телефона не существует",
        "en": "Phone number does not exist"
    }


class StudentEmailDoesNotExistResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Email mavjud emas",
        "ru": "Электронная почта не существует",
        "en": "Email does not exist"
    }


class StudentPasswordIncorrectResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Parol noto‘g‘ri",
        "ru": "Неверный пароль",
        "en": "Incorrect password"
    }


class PaymentTypeIncorrectResponse(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "payment_type noto‘g‘ri kiritildi",
        "ru": "payment_type указан неверно",
        "en": "payment_type is invalid",
    }


class CourseDoesNotExist400Response(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Course UUID noto‘g‘ri",
        "ru": "Неверный UUID курса",
        "en": "Invalid course UUID",
    }


class PromoCodeDoesNotExist400Response(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "Promo kod noto‘g‘ri",
        "ru": "Неверный промокод",
        "en": "Invalid promo code",
    }


class TeacherDoesNotExistResponse(BaseApiResponse):
    status_code = 404
    success = False
    msg = {
        "uz": "O‘qituvchi topilmadi",
        "ru": "Учитель не найден",
        "en": "Teacher not found"
    }


class TeacherUUIDDoesNotGiven(BaseApiResponse):
    status_code = 400
    success = False
    msg = {
        "uz": "O‘qituvchi UUID berilmadi",
        "ru": "UUID учителя не указан",
        "en": "Teacher UUID was not provided"
    }
