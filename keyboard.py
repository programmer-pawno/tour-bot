from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

start_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="📝 Пройти регистрацию", callback_data="start_registration")]
    ])
