import time
import datetime
from django.utils import timezone

from transactions.models.transaction import Transaction, TransactionStatus
from v1.transactions.services.payme.exception import *


def create_transaction(params):
    if account := params.get("account"):
        try:
            transaction = Transaction.objects.get(
                transaction_uuid=account['order_id']
            )
            if _id := params.get("id"):
                if transaction.payment_id != _id and transaction.payment_id:
                    raise CreateTransactionException.TransactionDoesNotFound()

        except Transaction.DoesNotExist:
            raise CreateTransactionException.TransactionDoesNotFound()
        except Exception as e:
            print(e)
            raise CreateTransactionException.TransactionDoesNotFound()

        else:
            if int(float(transaction.payment_price)) != int(params['amount']):
                raise CreateTransactionException.AmountIncorrect()

            if transaction.state != 1:
                raise CreateTransactionException.IncorrectState()

            if transaction.create_time_at == 0:
                transaction.create_time_at = int(time.time() * 1000)
            if transaction.timeout:
                if timezone.now() > transaction.timeout:
                    transaction.state = -1
                    transaction.reason = 4
                    transaction.save()
                    raise CreateTransactionException.TimeOut()

            return transaction

    else:
        raise CreateTransactionException.IncorrectDatForAccount()


def check_perform_transaction(params):
    if account := params.get("account"):
        try:
            transaction = Transaction.objects.get(
                transaction_uuid=account['order_id']
            )

        except Transaction.DoesNotExist:
            raise CheckPerformTransactionException.TransactionDoesNotFound()
        except Exception as e:
            print(e)
            raise CheckPerformTransactionException.TransactionDoesNotFound()
        else:

            if transaction.state != 1:
                raise CheckPerformTransactionException.IncorrectState()

            if int(float(transaction.payment_price)) != int(params['amount']):
                raise CheckPerformTransactionException.AmountIncorrect()

            return transaction

    else:
        raise CheckPerformTransactionException.IncorrectDatForAccount()


def perform_transaction(params):
    try:
        transaction = Transaction.objects.get(
            payment_id=params.get("id")
        )
    except Transaction.DoesNotExist:
        raise PerformTransactionException.TransactionDoesNotFound()

    else:
        if transaction.state == 1:
            if transaction.timeout:
                if timezone.now() > transaction.timeout:
                    transaction.state = -1
                    transaction.reason = 4
                    raise PerformTransactionException.TimeOut()

            transaction.state = 2
            transaction.timeout = None
            transaction.perform_time = int(time.time() * 1000)
            transaction.status = TransactionStatus.CONFIRMED
            transaction.save()

            return transaction

        elif transaction.state == 2:
            return transaction

        else:
            raise PerformTransactionException.OperationCannotBePerformed()


def cancel_transaction(params):
    try:
        transaction = Transaction.objects.get(
            payment_id=params.get("id")
        )
    except Transaction.DoesNotExist:
        raise CancelTransactionException.TransactionDoesNotFound()
    else:
        if transaction.state == 1:
            transaction.state = -1
            transaction.reason = int(params.get("reason"))
            transaction.perform_time = 0
            transaction.cancel_time = int(time.time() * 1000)
            transaction.status = TransactionStatus.REJECTED
            transaction.save()

            return transaction

        elif transaction.state == 2:
            if transaction.perform_time == 0:
                raise CancelTransactionException.CannotUndone()
            else:
                transaction.state = -2
                transaction.reason = params.get("reason")
                transaction.perform_time = 0
                transaction.cancel_time = int(time.time() * 1000)
                transaction.status = TransactionStatus.REJECTED
                transaction.save()

                return transaction

        else:
            return transaction


def check_transaction(params):
    try:
        transaction = Transaction.objects.get(
            payment_id=params.get("id")
        )
    except Transaction.DoesNotExist:
        raise CheckTransactionException.TransactionDoesNotFound()
    else:
        return transaction
