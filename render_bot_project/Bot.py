from aiogram import Bot, Dispatcher, types
from aiogram.types import ChatJoinRequest
import asyncio

TOKEN = "8465800226:AAHZ71T1LH2Q-GtCa4FUFpOoTRe5CXPU2HM"  # <-- Вставь токен

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.chat_join_request()
async def accept_request(join_request: ChatJoinRequest):
    try:
        await join_request.approve()  # принимаем заявку
        print(f"Accepted request from: {join_request.from_user.id}")
    except Exception as e:
        print("Error:", e)


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())