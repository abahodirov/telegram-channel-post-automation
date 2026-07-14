from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from storage import pending

router = Router()


@router.callback_query(F.data.startswith('approve:'))
async def approve(callback: CallbackQuery, bot: Bot):
    msg_id = int(callback.data.split(':', 1)[1])
    entry = pending.pop(msg_id, None)

    if entry is None:
        await callback.answer("No longer available", show_alert=True)
        return
    
    post_text, channel_id, channel_title = entry

    await bot.send_message(channel_id, post_text, parse_mode="HTML")

    await callback.message.edit_text(
        callback.message.text + '\n\n✅Approved and posted to channel.',
        reply_markup=None,
    )
    await callback.answer('Posted to channel.')

@router.callback_query(F.data.startswith('reject:'))
async def reject(callback: CallbackQuery):
    msg_id = int(callback.data.split(':', 1)[1])
    pending.pop(msg_id, None)

    await callback.message.edit_text(
        callback.message.text + '\n\n❌Rejected.'
    )
    await callback.answer('Rejected.')