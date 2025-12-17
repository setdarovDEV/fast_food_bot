from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup

from app.bot.buttons.reply import make_reply_buttons
from app.bot.dispatcher import dp
from app.bot.utils import user_exists_or_create


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    is_exists = user_exists_or_create(message.from_user)
    btns = ['🥙 Menyu', 'Savat 🛒', 'Bugungi buyurtmalarim']
    size = [2, 1]
    markup = make_reply_buttons(btns, size)
    await message.answer("Hello", reply_markup=markup)