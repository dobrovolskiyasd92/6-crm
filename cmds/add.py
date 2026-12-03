"""Module add order"""
import datetime
from uuid import uuid4

from orders import Order, make_order
from utils.args import parse_args
from utils.table import format_date
from utils.validators import validate_add_keys

def add_order(orders: list[Order], args: list):
    if not args:
        raise Exception("No args")
    raw = parse_args(args)
    validate_add_keys(raw)

    id_ = uuid4()
    title = raw.get('title')
    amount = raw.get('amount')
    email = raw.get('email')

    status, tags, created_at, due, closed_at = 'new', None, format_date(datetime.date.today()), None, None

    if raw.get('status'):
        status = raw.get('status')
    if raw.get('tags'):
        tags = raw.get('tags')
    if raw.get('created_at'):
        created_at = raw.get('created_at')
    if raw.get('due'):
        due = raw.get('due')
    if raw.get('closed_at'):
        closed_at = raw.get('closed_at')

    order = make_order(id_, title, amount, email, status, tags, created_at, due, closed_at)
    orders.append(order)
    return orders
