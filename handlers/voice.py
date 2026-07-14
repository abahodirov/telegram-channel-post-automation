from aiogram import Router, F, Bot
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart, Command
from io import BytesIO
import asyncio

from config import ADMIN_ID
from gemini_client import transcribe, write_channel_post, pick_channel
from storage import pending
from channels import load_channels
from handlers.admin import is_admin

router = Router()

@router.message(F.voice, F.func(lambda m: is_admin(m.from_user.id)))
async def voice(message: Message, bot: Bot):
    sub_id = message.from_user.id

    buffer = BytesIO()
    await bot.download(message.voice, destination=buffer)
    buffer.seek(0)

    try:
        transcript = await asyncio.to_thread(transcribe, buffer)
        post_text = await asyncio.to_thread(write_channel_post, transcript)
    except Exception as e:
        await message.answer(f'Error: {e}')
        return
    
    channels = load_channels()
    channel_key = await asyncio.to_thread(pick_channel, transcript, channels)

    if channel_key is None:
        await message.answer(
            "Couldn't identify which channel to post to.\n"
            "Please mention the channel name clearly."
        )
        return
    
    channel_info = channels[channel_key]

    try:
        post_text = await asyncio.to_thread(write_channel_post, transcript)
    except Exception as e:
        await message.answer(f'Post writing failed: {e}')
        return
    
    preview = f'{post_text}\n\n- <i>Posting to ➡️<b>{channel_info['title']}</b></i>'

    sent = await bot.send_message(sub_id, preview)
    pending[sent.message_id] = (post_text, channel_info['id'], channel_info['title'])

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[
            InlineKeyboardButton(text='✅Approve', callback_data=f'approve:{sent.message_id}'),
            InlineKeyboardButton(text='❌Reject', callback_data=f'reject:{sent.message_id}'),
        ]]
    )

    await bot.edit_message_reply_markup(
        chat_id=sub_id, message_id=sent.message_id, reply_markup=keyboard
    )



@router.message(CommandStart(), F.func(lambda m: is_admin(m.from_user.id)))
async def start(message: Message):
    await message.answer('Welcome!\n\nUse /help to see commands.')

@router.message(Command('help'), F.func(lambda m: is_admin(m.from_user.id)))
async def start(message: Message):
    await message.answer('Send voice message or and text prompt to start!\n\n/addadmin <admin_chat_id>\n/removeadmin <admin_chat_id>')


@router.message(F.func(lambda m: is_admin(m.from_user.id)))
async def prompt(message: Message, bot: Bot):
    sub_id = message.from_user.id

    transcript = message.text

    try:
        post_text = await asyncio.to_thread(write_channel_post, transcript)
    except Exception as e:
        await message.answer(f'Post writing failed: {e}')
        return
    
    channels = load_channels()
    channel_key = await asyncio.to_thread(pick_channel, transcript, channels)

    if channel_key is None:
        await message.answer(
            "Couldn't identify which channel to post to.\n"
            "Please mention the channel name clearly in your voice message."
        )
        return
    
    channel_info = channels[channel_key]

    try:
        post_text = await asyncio.to_thread(write_channel_post, transcript)
    except Exception as e:
        await message.answer(f'Post writing failed: {e}')
        return
    
    preview = f'{post_text}\n\n- <i>Posting to ➡️<b>{channel_info['title']}</b></i>'

    sent = await bot.send_message(sub_id, preview, parse_mode="HTML")
    pending[sent.message_id] = (post_text, channel_info['id'], channel_info['title'])

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[
            InlineKeyboardButton(text='✅Approve', callback_data=f'approve:{sent.message_id}'),
            InlineKeyboardButton(text='❌Reject', callback_data=f'reject:{sent.message_id}'),
        ]]
    )

    await bot.edit_message_reply_markup(
        chat_id=sub_id, message_id=sent.message_id, reply_markup=keyboard
    )



@router.message(~F.func(lambda m: is_admin(m.from_user.id)))
async def unauthorized(message: Message):
    await message.answer("Sorry, only admins can use.")