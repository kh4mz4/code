import hashlib

from core.conf.vars import CLICK
from transactions.models import TransactionStatus
from v1.transactions.services.click.load import transaction_load


def isset(data, columns):
    for column in columns:
        if data.get(column, None):
            return False
    return True


def webhook_error(request):
    click_trans_id = request.data.get("click_trans_id", None)
    service_id = request.data.get("service_id", None)
    transaction_uuid = request.data.get("merchant_trans_id", None)
    amount = request.data.get("amount", None)
    error = request.data.get("error", None)
    action = request.data.get("action", None)
    sign_time = request.data.get("sign_time", None)
    sign_string = request.data.get("sign_string", None)
    merchant_prepare_id = request.data.get("merchant_prepare_id", None) if action not in None and action == "1" else ""

    transaction = transaction_load(transaction_uuid)

    if transaction is None:
        return {
            "error": "-5",
            "error_note": "User does not exist"
        }

    transaction.payment_id = click_trans_id
    transaction.state = action
    transaction.save()
    if isset(request.data,
             ['click_trans_id', 'service_id', 'click_paydoc_id', 'amount', 'action', 'error', 'error_note', 'sign_time',
              'sign_string']) or (
            action == '1' and isset(request.data, ['merchant_prepare_id'])):
        return {
            'error': '-8',
            'error_note': 'Error in request from click'
        }

    signString = '{}{}{}{}{}{}{}{}'.format(
        click_trans_id, service_id, CLICK['secret_key'], transaction_uuid, merchant_prepare_id, amount, action,
        sign_time
    )
    encoder = hashlib.md5(signString.encode('utf-8'))
    signString = encoder.hexdigest()
    if signString != sign_string:
        return {
            'error': '-1',
            'error_note': 'SIGN CHECK FAILED!'
        }

    if action not in ['0', '1']:
        return {
            'error': '-3',
            'error_note': 'Action not found'
        }

    if not transaction:
        return {
            'error': '-5',
            'error_note': 'User does not exist'
        }

    if abs(float(amount) - float(transaction.amount) > 0.01):
        return {
            'error': '-2',
            'error_note': 'Incorrect parameter amount'
        }

    if transaction.status == TransactionStatus.CONFIRMED or error == '-1':
        return {
            'error': '-4',
            'error_note': 'Already paid'
        }

    if action == '1':
        if transaction_uuid != merchant_prepare_id:
            return {
                'error': '-6',
                'error_note': 'Transaction not found'
            }

    if transaction.status == TransactionStatus.REJECTED or int(error) < 0:
        return {
            'error': '-9',
            'error_note': 'Transaction cancelled'
        }

    return {
        'error': '0',
        'error_note': 'Success'
    }
