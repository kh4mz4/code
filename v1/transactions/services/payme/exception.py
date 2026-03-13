from rest_framework.exceptions import APIException


class CreateTransactionException:

    class TransactionDoesNotFound(APIException):
        status_code = 200
        error_code = -31050
        message = {
            "uz": "Buyurtma tolovni amalga oshirish jarayonida",
            "ru": "Транзакция в очереди",
            "en": "Order payment status is queued"
        }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class AmountIncorrect(APIException):
        status_code = 200
        error_code = -31001
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class IncorrectDatForAccount(APIException):
        status_code = 200
        error_code = -31099
        message =  {
            "uz": "Buyurtma tolovni amalga oshirish jarayonida",
            "ru": "Транзакция в очереди",
            "en": "Order payment status is queued"
        }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class IncorrectState(APIException):
        status_code = 200
        error_code = -31008
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class TimeOut(APIException):
        status_code = 200
        error_code = -31008
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail


class CheckPerformTransactionException:

    class TransactionDoesNotFound(APIException):
        status_code = 200
        error_code = -31050
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class IncorrectDatForAccount(APIException):
        status_code = 200
        error_code = -31099
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class IncorrectState(APIException):
        status_code = 200
        error_code = -31099
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class AmountIncorrect(APIException):
        status_code = 200
        error_code = -31001
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail


class PerformTransactionException:

    class TransactionDoesNotFound(APIException):
        status_code = 200
        error_code = -31003
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class OperationCannotBePerformed(APIException):
        status_code = 200
        error_code = -31008
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class TimeOut(APIException):
        status_code = 200
        error_code = -31008
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail


class CancelTransactionException:

    class TransactionDoesNotFound(APIException):
        status_code = 200
        error_code = -31003
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

    class CannotUndone(APIException):
        status_code = 200
        error_code = -31007
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail


class CheckTransactionException:

    class TransactionDoesNotFound(APIException):
        status_code = 200
        error_code = -31003
        message = {
                "uz": "Buyurtma tolovni amalga oshirish jarayonida",
                "ru": "Транзакция в очереди",
                "en": "Order payment status is queued"
            }

        def __init__(self, error_message: str = None):
            detail: dict = {
                "error": {
                    "code": self.error_code,
                    "message": self.message,
                    "data": error_message
                }
            }
            self.detail = detail

