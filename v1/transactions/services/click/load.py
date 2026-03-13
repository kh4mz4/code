from transactions.models import Transaction


def transaction_load(transaction_uuid):
    try:
        transaction = Transaction.objects.get(transaction_uuid=transaction_uuid)
    except Transaction.DoesNotExist:
        return None
    else:
        return transaction
