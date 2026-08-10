from aiogram import Router
from aiogram.types import Message


others_router = Router()


@others_router.message()
async def send_echo(message: Message, i18n: dict):
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.reply(text=i18n.get("no_echo"))