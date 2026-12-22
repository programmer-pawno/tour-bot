from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

start_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="📝 Пройти регистрацию", callback_data="start_registration")]
    ])

test_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="100 тысяч", callback_data="money_100")],
        [InlineKeyboardButton(text="1 лям 200 тысяч", callback_data="money_1200")]
    ])