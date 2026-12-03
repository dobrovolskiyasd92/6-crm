"""Модуль для изменения статуса заказа"""
from orders import Order
from utils.args import parse_args
from utils.table import stringify_table
from utils.validators import validate_status_keys, validate_status


def change_status_command(orders: list[Order], args: list):
    raw = parse_args(args)
    validate_status_keys(raw)
    id_ = raw.get("id")
    new_status: str = raw.get("status")

    if not validate_status(new_status):
        raise Exception("Invalid status")

    for order in orders:
        if order.get("id") == id_:
            order["status"] = new_status
            print(f'Status changed to {order["status"]}')
            stringify_table([order])
            break