"""Модуль для просмотра списка заказов"""
from orders import Order


def list_command(orders: list[Order]):
    for order in orders:
        print(f'{order["id"]} {order["title"]} {order["amount"]} {order["email"]} {order["status"]} {order["tags"]} '
              f'{order['created_at']} {order['due']} {order["closed_at"]}')