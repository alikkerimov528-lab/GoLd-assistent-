import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()
@dp.message(Command("start"))
async def cmd_start(message: Message):
 await message.answer(
 f"Привет, {message.from_user.first_name}! 👋\n"
 "Я GoLD assistant. Напиши /help, чтобы узнать, что я умею."
 )
@dp.message(Command("help"))
async def cmd_help(message: Message):
 await message.answer("Пока я умею только здороваться. Скоро научусь большему 🙂")
@dp.message()
async def echo(message: Message):
 await message.answer(f"Ты написал: {message.text}")
async def main():
 await dp.start_polling(bot)
if __name__ == "__main__":
 asyncio.run(main())
