from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from texts import text_start
router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(text_start)
