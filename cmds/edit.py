"""Модуль для редактирования заказа"""
from orders import Order
from utils.args import parse_args, parse_date
from utils.validators import validate_edit_keys
from utils.table import stringify_table

def edit_command(orders: list[Order], args: list):
    if not args:
        raise Exception("No args")
    raw = parse_args(args)
    validate_edit_keys(raw)

    id_ = raw.get('id')


    for order in orders:
        if order.get('id') == id_:
            if raw.get("title"):
                order["title"] = raw["title"]
            if raw.get("amount"):
                order["amount"] = float(raw["amount"])
            if raw.get("email"):
                order["email"] = raw["email"]
            if raw.get("status"):
                order["status"] = raw["status"]
            if raw.get("tags"):
                order["tags"] = raw["tags"]
            if raw.get("created_at"):
                order["created_at"] = parse_date(raw["created_at"])
            if raw.get("due"):
                order["due"] = parse_date(raw["due"])
            if raw.get("closed_at"):
                order["closed_at"] = parse_date(raw["closed_at"])
            print(stringify_table(order))
            return

    raise Exception("No such order")
