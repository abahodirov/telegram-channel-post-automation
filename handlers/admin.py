from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

from config import ADMIN_ID
from admins import load_admins, add_admin, remove_admin

router = Router()

def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_ID or user_id in load_admins()

@router.message(Command('addadmin'))
async def addadmin(message: Message, command: CommandObject):
    if not is_admin(message.from_user.id):
        await message.answer("You are not allowed to use this command.")
        return
    
    if command.args is None:
        await message.answer('Usage: /addadmin <admin_chat_id>')
        return
    
    try:
        new_adminid = int(command.args.strip())
    except ValueError:
        await message.answer("Invalid chat id. Must be a number.")
        return
    
    added = add_admin(new_adminid)

    if added:
        await message.answer(f'✅Added {new_adminid} as admin.')
    else:
        await message.answer(f'{new_adminid} is already an admin.')


@router.message(Command('removeadmin'))
async def removeadmin(message: Message, command: CommandObject):
    if not is_admin(message.from_user.id):
        await message.answer("You are not allowed to use this command.")
        return
    
    if message.from_user.id not in ADMIN_ID:
        await message.answer("Only base admins can remove admins.")
        return
    
    if command.args is None:
        await message.answer("Usage /removeadmin <admin_chat_id>")
        return
    
    try:
        targetid = int(command.args.strip())
    except ValueError:
        await message.answer('Invalid chat id. Must be a number.')
        return
    
    if targetid in ADMIN_ID:
        await message.answer("Can't remove base admin.")
        return
    
    removed = remove_admin(targetid)

    if removed:
        await message.answer(f"✅ Removed {targetid} from admins.")
    else:
        await message.answer(f'{targetid} was not an admin.')