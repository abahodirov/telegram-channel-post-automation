import json
import os

ADMINS = 'admins.json'


def load_admins() -> set[int]:
    if not os.path.exists(ADMINS):
        return set()
    
    with open(ADMINS, 'r', encoding='utf-8') as f:
        content = f.read().strip()

    if not content:
        return set()
    
    try:
        return set(json.loads(content))
    except json.JSONDecodeError:
        return set()
    
def save_admins(admins: set[int]) -> None:
    with open(ADMINS, 'w', encoding='utf-8') as f:
        json.dump(list(admins), f, ensure_ascii=False, indent=2)


def add_admin(chat_id: int) -> bool:
    admins = load_admins()
    if chat_id in admins:
        return False
    admins.add(chat_id)
    save_admins(admins)
    return True

def remove_admin(chat_id: int) -> bool:
    admins = load_admins()
    if chat_id not in admins:
        return False
    admins.discard(chat_id)
    save_admins(admins)
    return True