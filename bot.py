import asyncio, requests
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

BOT_TOKEN = "9228066072:AAHjs2yiJM7fbyPRU0aXGTEYp7FF9OzYXWc"
ADMIN_ID = ["1501602724", "5689836304"]
WEBAPP_URL = "https://babkovinositel777-boop.github.io/www/"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message()
async def start(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Открыть мини-апп", web_app=WebAppInfo(url=WEBAPP_URL))],
            [InlineKeyboardButton(text="Вывести код", callback_data="show_code")]
        ])
        await message.answer("Панель управления", reply_markup=kb)

@dp.callback_query()
async def cb(call: types.CallbackQuery):
    if call.data == "show_code":
        requests.post("https://babkovinositel777-boop.github.io/www/admin/show_code")
        await call.answer("Код запрошен")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
