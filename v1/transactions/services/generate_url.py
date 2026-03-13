import json
import base64

from core.conf.vars import UZUM as uzum
from core.conf.vars import CLICK as click
from core.conf.vars import PAYME as payme


def generate_payme(order_id, amount):
    pay_link = f'https://checkout.paycom.uz/'
    # pay_link = f'https://test.paycom.uz/'
    params = f'm={payme.get("service_id")};ac.order_id={order_id};a={1000}00;c={payme.get("call_back_url")}'
    print("payme params = ", params)
    encode_params = base64.b64encode(params.encode("utf-8")).decode('utf-8')
    print("encode params = ", encode_params)
    return f'{pay_link}{encode_params}'


def generate_click(order_id, amount):
    service_id = click.get("service_id")
    merchant_id = click.get("merchant_id")
    click_url = "https://my.click.uz/services/pay"
    url = f"{click_url}?service_id={service_id}&merchant_id={merchant_id}&amount={amount}&transaction_param={order_id}"
    if return_url := click.get("return_url"):
        url += f"&return_url={return_url}"

    return url


def generate_url(payment_type, order_id, amount) -> str:
    if payment_type == "PAYME":
        url = generate_payme(order_id, amount)
    elif payment_type == "CLICK":
        url = generate_click(order_id, amount)
    elif payment_type == "UZUM":
        url = ""
    elif payment_type == "VISA":
        url = ""
    else:
        url = ""

    return url
