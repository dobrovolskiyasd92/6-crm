"""Модуль для просмотра списка заказов"""
import datetime
from orders import Order
from utils.args import parse_args
from utils.table import stringify_table
from utils.validators import validate_list_keys


def list_command(orders: list[Order], args: list[str]):
    raw = parse_args(args)
    validate_list_keys(raw)
    result = list(orders)
    if raw.get('overdue'):
        today = datetime.date.today()
        result = [o for o in result if o['due'] and o['due'] < today and o['status'] not in ('done', 'canceled')]
    if raw.get('tag'):
        result = [o for o in result if raw['tag'] in (o['tags'] or [])]
    if raw.get('limit'):
        limit = int(raw['limit'])
        if limit <= 0:
            raise ValueError('Invalid limit')
        result = result[:limit]
    return stringify_table(result)
