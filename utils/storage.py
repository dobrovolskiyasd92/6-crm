import json

from utils.table import format_date
from utils.args import parse_date


def load(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)['orders']
            orders = []
            for order in data:
                o = {
                    "id": order["id"],
                    "title": order["title"],
                    "amount": order["amount"],
                    "email": order["email"],
                    "status": order["status"],
                    "tags": order["tags"],
                    "created_at": parse_date(order["created_at"]) if order["created_at"] else None,
                    "due": parse_date(order["due"]) if order["due"] else None,
                    "closed_at": parse_date(order["closed_at"]) if order["closed_at"] else None
                }
                orders.append(o)



    except FileNotFoundError:
        print("File not exist")
    return orders



def save(path, orders):

    data = {
        "orders": [
            {
                "id": order["id"],
                "title": order["title"],
                "amount": order["amount"],
                "email": order["email"],
                "status": order["status"],
                "tags": order["tags"],
                "created_at": format_date(order["created_at"]) if order["created_at"] else None,
                "due": format_date(order["due"]) if order["due"] else None,
                "closed_at": format_date(order["closed_at"]) if order["closed_at"] else None

            } for order in orders
        ]
    }

    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except FileNotFoundError:
        print("File not exist")
