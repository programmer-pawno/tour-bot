from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from keyboard import start_kb, test_kb
from texts import text_start
from utils import User

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(text_start, parse_mode='HTML', reply_markup=start_kb)



