from aiogram import Router
from aiogram.types import ChatMemberUpdated
from aiogram.filters.chat_member_updated import ChatMemberUpdatedFilter, IS_NOT_MEMBER, ADMINISTRATOR

from channels import add_channel, remove_channel

router = Router()

@router.my_chat_member(
    ChatMemberUpdatedFilter(member_status_changed=IS_NOT_MEMBER >> ADMINISTRATOR)
)
async def addedtochannel(event: ChatMemberUpdated):
    if event.chat.type != 'channel':
        return
    
    add_channel(event.chat.id, event.chat.title)


@router.my_chat_member(
    ChatMemberUpdatedFilter(member_status_changed=ADMINISTRATOR >> IS_NOT_MEMBER)
)
async def removedfromchannel(event: ChatMemberUpdated):
    if event.chat.type != 'channel':
        return
    
    remove_channel(event.chat.id)