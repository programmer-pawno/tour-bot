from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

inl = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="Зарегистрироваться",callback_data="register",)],
        [InlineKeyboardButton(text="Подобрать тур",callback_data="select_tour",)],
    ])
