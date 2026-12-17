from aiogram import Bot, Dispatcher
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
API_TOKEN = "9287473595:AAHQuKi_JVPyzUOqjWMiXAPHHQWVW8xwNk4"
logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
await message.answer("Привіт! Бот працює.")
async def main():
await dp.start_polling(bot)
if name == "main":
asyncio.run(main())
