"""Модуль для просмотра списка заказов"""
import datetime
from orders import Order
from utils.args import parse_args
from utils.table import stringify_table
from utils.validators import validate_list_keys


def list_command(orders: list[Order], args: list[str]):
    raw = parse_args(args)
    validate_list_keys(raw)
    listed_orders = []
    if not args:
        listed_orders = orders

    for order in orders:
        if raw.get("overdue"):
            if order["due"] and datetime.date.today() > order['due'] and not order['closed_at']:
                listed_orders.append(order)

        if raw.get("tag"):
            if raw["tag"] in order['tags']:
                listed_orders.append(order)

    if raw.get("limit"):
        try:
            limit = int(raw["limit"])
        except ValueError:
            raise ValueError("Limit must be an integer")

        if limit > len(listed_orders):
            raise ValueError("Limit must be less than the number of listed orders")
        listed_orders = listed_orders[:limit]


    return stringify_table(listed_orders)
