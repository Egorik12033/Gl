import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "8903377158:AAG25aI5nZ4jia3X2SM69kmShEUY3RqWN20"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_main_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Заказать эдит", callback_data="order")],
            [InlineKeyboardButton(text="Прайс", callback_data="price")],
            [InlineKeyboardButton(text="Работы", callback_data="works")],
            [InlineKeyboardButton(text="Обучение", callback_data="courses")],
        ]
    )
    return keyboard

@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    welcome_text = (
        "🎥 Добро пожаловать в студию видеомонтажа! 🎥\n\n"
        "✨ Я делаю качественные эдиты для:\n"
        "• TikTok\n"
        "• Instagram\n\n"
        "🔥 Почему выбирают меня?\n"
        "✅ Быстрая работа\n"
        "✅ Доступные цены\n"
        "✅ Индивидуальный подход\n"
        "✅ Я делаю эдиты по типу км, фильм, манга, машинки\n\n"
        "👇 Выберите действие ниже:"
    )
    await message.answer(welcome_text, reply_markup=get_main_keyboard(), parse_mode="Markdown")

@dp.callback_query(F.data == "order")
async def order_button(callback: types.CallbackQuery):
    await callback.answer()
    text = "📩 Для заказа эдита свяжитесь со мной:\n\n👤 @qoeso\n\n✨ Жду ваших идей!"
    await callback.message.answer(text, parse_mode="Markdown")

@dp.callback_query(F.data == "price")
async def price_button(callback: types.CallbackQuery):
    await callback.answer()
    text = "💵 Наш прайс-лист:\n\nhttps://t.me/+jV-CZu0caFkzNGQy"
    await callback.message.answer(text, parse_mode="Markdown")

@dp.callback_query(F.data == "works")
async def works_button(callback: types.CallbackQuery):
    await callback.answer()
    text = "🎬 Посмотреть наши работы можно здесь:\n\nhttps://t.me/+zMuK0Hzs_HdjZDYy\n\n⭐ Оцените качество!"
    await callback.message.answer(text, parse_mode="Markdown")

@dp.callback_query(F.data == "courses")
async def courses_button(callback: types.CallbackQuery):
    await callback.answer()
    text = "📚 Обучение км эдитам и не только:\n\nhttps://t.me/+J4p0s6I9jtwzZjIy"
    await callback.message.answer(text, parse_mode="Markdown")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())