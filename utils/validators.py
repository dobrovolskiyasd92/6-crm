"""Модули для проверки введенных данных"""
import re

################################ Валидация email ################################
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


def is_valid_email(email: str) -> bool:
    return re.match(email_pattern, email) is not None


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

################################ Валидация статуса ################################

STATUSES = ('new', 'in_progress', 'done', 'canceled')


def validate_status(status):
    if status in STATUSES:
        return True
    else:
        return False


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

################################ Валидация ключей ADD ################################

VALID_ADD_KEYS = {'id', 'title', 'amount', 'email', 'status', 'tags', 'created_at', 'due', 'closed_at'}


def validate_add_keys(add_keys: dict):
    check_keys_set = set()
    for key in add_keys:
        check_keys_set.add(key)
    if not check_keys_set.issubset(VALID_ADD_KEYS):
        raise Exception("Invalid command. Use ...")

    if not add_keys.get('title'):
        raise Exception("No title")
    if not add_keys.get('amount'):
        raise Exception("No amount")
    if not add_keys.get('email'):
        raise Exception("No email")


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

################################ Валидация ключей EDIT ################################

VALID_EDIT_KEYS = {'id', 'title', 'amount', 'email', 'created_at', 'due', 'closed_at'}


def validate_edit_keys(edit_keys: dict):
    check_keys_set = set()
    for key in edit_keys:
        check_keys_set.add(key)
    if not check_keys_set.issubset(VALID_EDIT_KEYS):
        raise Exception("Invalid command. Use ...")
    if len(edit_keys) > 7:
        raise Exception("Too many keys")

    if not edit_keys.get("id"):
        raise Exception("No id")
    if not (edit_keys.get("title") or edit_keys.get("amount") or edit_keys.get("email") or edit_keys.get(
            "status") or edit_keys.get("tags") or edit_keys.get("created_at") or edit_keys.get("due") or edit_keys.get(
        "closed_at")):
        raise ValueError('Nothing to edit')


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

def validate_remove_keys(remove_keys: dict):
    if len(remove_keys) > 1:
        raise ValueError("Too many keys")
    for key in remove_keys:
        if key != "id":
            raise ValueError("Invalid command. Use ...")


################################ Валидация ключей LIST ################################

VALID_LIST_KEYS = {"overdue", "tag", "limit"}


def validate_list_keys(list_keys: dict):
    check_keys_set = set()
    for key in list_keys:
        check_keys_set.add(key)
    if not check_keys_set.issubset(VALID_LIST_KEYS):
        raise Exception("Invalid command. Use ...")


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

################################ Валидация ключей STATUS ################################

VALID_STATUS_KEYS = {"id"}


def validate_status_keys(status_keys: dict):
    check_keys_set = set()
    for key in status_keys:
        check_keys_set.add(key)
    if not check_keys_set.issubset(VALID_STATUS_KEYS) or len(status_keys) != 1:
        raise Exception("Invalid command. Use ...")


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#

################################ Валидация ключей TAGS ################################

VALID_TAGS_KEYS = {"id", "add", "remove"}


def validate_tags_keys(tags_keys: dict):
    check_keys_set = set()
    for key in tags_keys:
        check_keys_set.add(key)
    if not check_keys_set.issubset(VALID_TAGS_KEYS):
        raise Exception("Invalid command. Use 'id', 'add', 'remove'")
    if len(tags_keys) > 3:
        raise Exception("Too many keys")
    if not 'id' in check_keys_set:
        raise Exception("Invalid command. Use id")

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++#
