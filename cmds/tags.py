"""Модуль добавления/удаления тегов"""
from orders import Order
from utils.args import parse_args
from utils.validators import validate_tags_keys


def tags_command(orders: list[Order], args: list):
    if not args:
        raise Exception("No args")

    raw = parse_args(args)
    validate_tags_keys(raw)
    id_ = raw.get('id')

    add_raw = raw.get('add')
    remove_raw = raw.get('remove')

    if not add_raw and not remove_raw:
        raise Exception("Nothing to edit: pass --add and/or --remove")

    for order in orders:
        if order.get('id') != id_:
            continue

        # защита от None (на случай старых данных)
        tags = set(order.get('tags') or [])

        if add_raw:
            new_tags = {t.strip() for t in add_raw.split(',') if t.strip()}
            tags |= new_tags

        if remove_raw:
            del_tags = {t.strip() for t in remove_raw.split(',') if t.strip()}
            tags -= del_tags

        order['tags'] = sorted(tags)  # или list(tags), если порядок не важен
        return

    raise Exception(f"Order with id={id_} not found")
