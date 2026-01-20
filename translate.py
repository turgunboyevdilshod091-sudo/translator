from aiogram import Dispatcher, Bot, types, F
import asyncio
from aiogram.filters import command, CommandStart
from aiogram.types import CallbackQuery, Message, ForceReply
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardMarkup, InlineKeyboardButton
from deep_translator import GoogleTranslator
from gtts import gTTS

bot=Bot(token='8303039053:AAFgRmE1QEp-x16CRQz23jXe_gsrAD_oDqc')
dp=Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name}\n Translate botga xush kelibsiz")
    await msg.answer("Tarjima qilish uchun matn yuboring\n Mensizga ingliz tiliga tarjima qilib beraman")

@dp.message(F.text)
async def do_translate(msg:Message):
    try:
        t = GoogleTranslator(source="auto", target="en").translate(msg.text)
        tts = gTTS(text=t, lang='en')
        tts.save('n.mp3')
        voice1=types.FSInputFile('n.mp3')
        await msg.answer(t)
        await msg.answer_voice(voice=voice1)
    except:
        await msg.answer("Tarjima qilib bo'lmadi ❌")

@dp.message(F.text)
async def voice_handler(msg:Message):
    tts = gTTS(text=msg.text, lang='en')
    await msg.answer_voice(voice=tts)

async def main():
    print('Bot is start...')
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())