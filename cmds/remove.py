"""Модуль удаления заказа"""
from orders import Order
from utils.args import parse_args
from utils.validators import validate_remove_keys


def remove_command(orders: list[Order], args: list):
    if not args:
        raise Exception("No args")

    raw = parse_args(args)
    validate_remove_keys(raw)

    id_ = raw["id"]

    for order in orders:
        if order.get("id") == id_:
            orders.remove(order)
            return
    raise Exception("No such order")
