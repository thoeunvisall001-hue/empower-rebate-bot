import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.storage.memory import MemoryStorage

# New Bot Token (from BotFather)
BOT_TOKEN = "8649679744:AAGPVii9GY7iKYmZEcuaFt9z18-Q7qoxKfk"

NEW_ACCOUNT_LINK = "https://one.toexness.com/boarding/sign-up/a/xau1989"
PERSONAL_AREA_LINK = "https://my.exness.com/"
TELEGRAM_CONTACT = "https://t.me/Thoeun_Visall"
WEBSITE = "https://empowerrebate.com"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

def main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 បើកគណនី Exness ថ្មីជាមួយ THOEUN VISALL", url=NEW_ACCOUNT_LINK)],
        [InlineKeyboardButton(text="🔄 ប្តូរ Partner (ចូល Personal Area)", url=PERSONAL_AREA_LINK)],
        [InlineKeyboardButton(text="📞 ទំនាក់ទំនង THOEUN VISALL", url=TELEGRAM_CONTACT)],
        [InlineKeyboardButton(text="🌐 Website Empower Rebate", url=WEBSITE)]
    ])

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "សួស្ដី! សូមស្វាគមន៍មកកាន់ **Empower Rebate** 📈\n\n"
        "👉 **បើកគណនីថ្មី** ៖ ចុចប៊ូតុងទី១\n\n"
        "👉 **ប្តូរ Partner** ៖\n"
        "1. ចុចប៊ូតុងទី២ ដើម្បីចូល Exness Personal Area\n"
        "2. ចូលទៅផ្នែក **Live** → ស្នើសុំប្តូរ Partner\n"
        "3. ដាក់ Referral Link របស់ខ្ញុំ៖\n"
        f"`{NEW_ACCOUNT_LINK}`\n\n"
        "👉 **ទំនាក់ទំនង** ៖ ចុចប៊ូតុងទី៣\n"
        "👉 **Website** ៖ ចុចប៊ូតុងទី៤",
        reply_markup=main_keyboard(),
        parse_mode="Markdown"
    )

async def main():
    print("Empower Rebate Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
