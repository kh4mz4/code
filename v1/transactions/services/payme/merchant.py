import time
import datetime


from transactions.models import TransactionStatus, Transaction, TransactionType
from v1.transactions.services.payme import check


class PaymeMerchantService:

    class CreateTransaction:

        def __call__(self, params: dict, _id: int):
            transaction = check.create_transaction(params)

            transaction.payment_id = params['id']
            transaction.create_time_at = params['time']
            transaction.status = TransactionStatus.WAITING
            transaction.save()

            return {
                "jsonrpc": "2.0",
                "id": _id,
                "result": {
                    "create_time": transaction.create_time_at,
                    "transaction": str(transaction.transaction_uuid),
                    "state": transaction.state
                }
            }

    class CheckPerformTransaction:

        def __call__(self, params: dict, _id: int):
            transaction = check.check_perform_transaction(params)

            return {
                "jsonrpc": "2.0",
                "id": _id,
                "result": {
                    "allow": True,
                    # "additional": {
                    #     "field_name": ""
                    # },
                    # "detail": {
                    #     "receipt_type": 0,  # тип фискального чека
                    #     "shipping": {  # доставка, необязательное поле
                    #         "title": "",
                    #         "price": transaction.payment_price
                    #     },
                    #     "items": [  # товарная позиция, обязательное поле для фискализации
                    #         {
                    #             "discount": transaction.payment_price_discount,  # Скидка с учетом количества товаров или услуг в тийинах
                    #             "title": transaction.course.title,  # нааименование товара или услуги
                    #             "price": transaction.payment_price,  # цена за единицу товара или услуги, сумма указана в тийинах
                    #             "count": 1,  # кол-во товаров или услуг
                    #             "code": "00702001001000001",  # код *ИКПУ обязательное поле
                    #             "units": 241092,  # значение изменится в зависимости от вида товара
                    #             "vat_percent": 15,  # обязательное поле, процент уплачиваемого НДС для данного товара или услуги
                    #             "package_code": "123456"  # Код упаковки для конкретного товара или услуги, содержится на сайте в деталях найденного ИКПУ.
                    #         }
                    #     ]
                    # }

                }
            }

    class PerformTransaction:

        def __call__(self, params, _id):
            transaction = check.perform_transaction(params)

            return {
                    "jsonrpc": "2.0",
                    "id": _id,
                    "result": {
                        "perform_time": transaction.perform_time,
                        "transaction": str(transaction.transaction_uuid),
                        "state": int(transaction.state),
                    }
                }

    class CancelTransaction:

        def __call__(self, params: dict, _id: int):
            transaction = check.cancel_transaction(params)

            return {
                    "jsonrpc": "2.0",
                    "id": _id,
                    "result": {
                        "perform_time": transaction.perform_time,
                        "cancel_time": transaction.cancel_time,
                        "transaction": str(transaction.transaction_uuid),
                        "state": int(transaction.state),
                    }
                }

    class CheckTransaction:

        def __call__(self, params, _id):
            transaction = check.check_transaction(params)

            return {
                    "jsonrpc": "2.0",
                    "id": _id,
                    "result": {
                        "create_time": int(transaction.create_time_at),
                        "perform_time": transaction.perform_time,
                        "cancel_time": transaction.cancel_time,
                        "transaction": transaction.transaction_uuid,
                        "state": transaction.state,
                        "reason": transaction.reason,
                    }
                }

    class GetStatement:

        def __call__(self, params: dict, _id: int):
            from_time = int(params['from'])
            to_time = int(params['to'])

            try:
                result = []

                transactions = Transaction.objects.filter(
                    payment_type=TransactionType.PAYME, create_time_at__gte=from_time, create_time_at__lte=to_time
                )

                for transaction in transactions:
                    result.append({
                        "id": transaction.payment_id,
                        "time": transaction.create_time_at,
                        "amount": transaction.payment_price,
                        "account": {
                            "order_id": transaction.transaction_uuid
                        },
                        "create_time": transaction.create_time_at,
                        "perform_time": transaction.perform_time,
                        "cancel_time": transaction.cancel_time,
                        "transaction": transaction.transaction_uuid,
                        "state": transaction.state,
                        "reason": transaction.reason,
                        # "receivers": [
                        #
                        # ],
                    })

                return {
                    "jsonrpc": "2.0",
                    "id": _id,
                    "result": {
                        "transactions": result
                    }
                }

            except Exception as e:
                print("error: ", e)
                raise {
                    "error": e,
                    "error_code": -31008
                }
