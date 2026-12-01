"""Модуль для просмотра списка заказов"""
from datetime import date

from orders import Order

def format_date(d: date):
    return d.strftime("%Y-%m-%d")

def list_command(orders: list[Order]):
    headers = ["ID", "Title", "Amount", "Email", "Status", "Tags", "Created At", "Due At", "Closed At"]
    rows = []
    for order in orders:
        tags = ",".join(sorted(order["tags"])) if order["tags"] else "--"
        rows.append([
            order["id"],
            order["title"],
            order["amount"],
            order["email"],
            order["status"],
            tags,
            format_date(order["created_at"]) if order["created_at"] else "--",
            format_date(order["due"]) if order["due"] else "--",
            format_date(order["closed_at"]) if order["closed_at"] else "--"
        ])

    column_width =[len(header) for header in headers]
    for row in rows:
        for index, column in enumerate(row):
            column_width[index] = max(column_width[index], len(str(column)))

    def fmt_row(row):
        return " | ".join(f"{column:<{column_width[index]}}" for index, column in enumerate(row))

    output = []
    output.append(fmt_row(headers))
    output.append("-+-".join("-" * w for w in column_width))
    for row in rows:
        output.append(fmt_row(row))

    return "\n".join(output)

