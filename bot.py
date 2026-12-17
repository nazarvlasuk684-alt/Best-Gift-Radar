from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
import asyncio
API_TOKEN = '9287473595:AAHQuKi_JVPyzUOqjWMiXAPHHQWVW8xwNk4'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
@dp.message(CommandStart())
async def start(message):
    await message.answer("Привіт! Бот працює.")
async def main():
    await dp.start_polling(bot)
if __name__ == '__main__':
    asyncio.run(main())
