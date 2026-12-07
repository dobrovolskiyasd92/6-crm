import os
from shlex import split
from cmds.help import help_command
from cmds.list import list_command
from cmds.add import add_order
from cmds.edit import edit_command
from cmds.remove import remove_command
from cmds.status import change_status_command
from cmds.tags import tags_command
from utils.storage import load, save

PATH = 'orders.json'


def main():
    if not os.path.exists(PATH):
        print("Create Orders...")
        with open(PATH, 'w') as f:
            f.write('{"orders":[]}')

    orders = load(PATH)

    print("Orders manager. Input 'help' for help")
    while True:
        try:
            raw_string = input("> ").strip()
            parts = split(raw_string)
            cmd, args = parts[0], parts[1:]

            match cmd:
                case "help":
                    help_command()
                case "list":
                    print(list_command(orders, args))
                case "add":
                    add_order(orders, args)
                case "remove":
                    remove_command(orders, args)
                case "edit":
                    edit_command(orders, args)
                case "tags":
                    tags_command(orders, args)
                case 'status':
                    change_status_command(orders, args)
                case 'exit':
                    print("Goodbye!")
                    save(PATH, orders)
                    break
                case _:
                    print("Invalid command")



        except KeyboardInterrupt:
            save(PATH, orders)
            print("Exiting...")
            break
        except EOFError:
            save(PATH, orders)
            print("Exiting...")
            break
        except Exception as e:
            print(f"[ERROR]: {e}")


if __name__ == "__main__":
    main()

# Итоговые команды в приложении:
# list — вывести таблицу заказов (id, title, amount, status, due).
#
#     •    --overdue,
#
#     •    --tag=... (фильтр по тегу),
#
#     •    --limit=N.
#
# add --title "..." --amount 123.45 --email user@ex.com [--due "..."] [--tags "a,b,c"
#
# remove --id <uuid> — удалить заказ по id.
#
# edit --id <uuid> [--title ...] [--amount ...] [--email ...] [--due ...] — редактирование только переданных полей.
#
# tags --id <uuid> [--add a,b] [--remove x,y] — управление тегами (множество).
#
# status --id <uuid> status — изменение статуса
