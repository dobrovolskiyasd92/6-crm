"""Модуль для изменения статуса заказа"""
from orders import Order
from utils.args import parse_args
from utils.table import stringify_table
from utils.validators import validate_status_keys, validate_status


def change_status_command(orders: list[Order], args: list):
    status = args[-1]
    if not validate_status(status):
        raise Exception("Invalid status")
    raw = parse_args(args[0:-1])
    validate_status_keys(raw)
    id_ = raw.get("id")

    for order in orders:
        if order.get("id") == id_:
            order["status"] = status
            print(f'Status changed to {order["status"]}')
            print(stringify_table([order]))
            return

    raise Exception("Nothing to change")