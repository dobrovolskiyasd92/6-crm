"""Модуль парсинга разбора аргументов"""
import email
from datetime import date, datetime

def parse_date(date_str: str) -> date:
    return datetime.strptime(date_str, '%Y-%m-%d').date()


# def parse_args(args: list) -> dict:
#     raw_args = []
#     for arg in args:
#         raw_args.append(arg.replace('--', '').split('=')[1])
#     args_dict = dict(zip(raw_args[::2], raw_args[1::2]))
#     return args_dict

def parse_args(args: list) -> dict:
  result, i = {}, 0
  while i < len(args):
      arg = args[i]
      if arg.startswith('--'):
          key = arg[2:]
          if '=' in key:
              key, value = key.split('=', 1)
          elif i + 1 < len(args) and not args[i + 1].startswith('--'):
              i += 1
              value = args[i]
          else:
              value = True
          result[key] = value
      i += 1
  return result