from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

start_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="Зарегистрироваться",callback_data="register",)],
        [InlineKeyboardButton(text="Подобрать тур",callback_data="select_tour",)],
    ])
