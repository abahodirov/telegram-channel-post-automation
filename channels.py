import os
import json

CHANNELS = "channels.json"

def load_channels() -> dict:
    if not os.path.exists(CHANNELS):
        return {}
    
    with open(CHANNELS, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    
    if not content:
        return {}
    
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {}

def save_channels(channels: dict) -> None:
    with open(CHANNELS, 'w', encoding='utf-8') as f:
        json.dump(channels, f, ensure_ascii=False, indent=2)


def add_channel(chat_id: int, title: str) -> None:
    channels = load_channels()
    key = title.strip().lower()
    channels[key] = {'id': chat_id, "title": title}
    save_channels(channels) 

def remove_channel(chat_id: int) -> None:
    channels = load_channels()
    key = next(
        (k for k, v in channels.items() if v['id'] == chat_id), None
    )
    if key:
        del channels[key]
        save_channels(channels)