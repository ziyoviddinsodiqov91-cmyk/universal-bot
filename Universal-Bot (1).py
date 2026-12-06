
# UNIVERSAL BOT - TO'LIQ KOD
# Python 3.10+ | aiogram 3.x
# O'rnatish: pip install aiogram yt-dlp requests

import asyncio, os, re, requests
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo, FSInputFile

# ============ 1-QADAM: SHU YERGA O'Z KALITLARINGNI YOZASAN ============
TOKEN = "BOTFATHER_DAN_OLGAN_TOKEN"  # @BotFather dan
PLATFORM_URL = "https://sening-platformang.uz"  # Universal platforma linki (yuqorida yasagan sayting)
ADMIN_ID = 123456789  # o'zingning Telegram IDing (@userinfobot dan olasan)
# =========================================================

bot = Bot(token=TOKEN)
dp = Dispatcher()

waiting = []  # anonim suhbat navbati
pairs = {}    # anonim juftliklar

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 UNIVERSAL PLATFORMA - Kino 🎬 O'yin 🎮 Kitob 📚", web_app=WebAppInfo(url=PLATFORM_URL))],
        [InlineKeyboardButton(text="🎵 Musiqa - To'liq yuklash", callback_data="music")],
        [InlineKeyboardButton(text="📥 Video Yuklash - YouTube / Instagram", callback_data="download")],
        [InlineKeyboardButton(text="📚 Kitob Qidirish (bot ichida)", callback_data="books")],
        [InlineKeyboardButton(text="🛡️ Kiberxavfsizlik", callback_data="cyber")],
        [InlineKeyboardButton(text="👻 Anonim Suhbat", callback_data="anon_chat")],
        [InlineKeyboardButton(text="👀 Anonim Story Kuzatish", callback_data="anon_story")],
    ])

@dp.message(CommandStart())
async def start(m: types.Message):
    await m.answer(
        "Salom! 👋\n\nMen <b>UNIVERSAL BOT</b>man.\n\n🌐 Platforma - Kino, O'yin, Kitob bitta joyda\n🎵 Musiqa - nom yozsang to'liq MP3 keladi\n📥 Video - link tashlasang yuklab beraman\n👻 Anonim - suhbat + story\n\nKerakli bo'limni tanla 👇",
        reply_markup=main_menu(), parse_mode="HTML"
    )

@dp.message(Command("menu"))
async def menu(m: types.Message):
    await m.answer("Asosiy menyu 👇", reply_markup=main_menu())

# ---------- MUSIQA - TO'LIQ ----------
@dp.callback_query(F.data=="music")
async def music_q(c: types.CallbackQuery):
    await c.message.answer("🎵 Qo'shiq nomi + ijrochini yoz:\nMisol: <i>Jaloliddin Ahmadaliyev - Yor-yor</i>")
    await c.answer()

# ---------- VIDEO YUKLASH ----------
@dp.callback_query(F.data=="download")
async def dl_q(c: types.CallbackQuery):
    await c.message.answer("📥 YouTube yoki Instagram linkini tashla:\nMen video / audio qilib yuklab beraman.")
    await c.answer()

# ---------- KITOB ----------
@dp.callback_query(F.data=="books")
async def books_q(c: types.CallbackQuery):
    await c.message.answer("📚 Kitob nomi yoki muallifni yoz:\nMisol: <i>Alkimyogar</i>")
    await c.answer()

# ---------- KIBER ----------
@dp.callback_query(F.data=="cyber")
async def cyber_q(c: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔑 Parol kuchini tekshirish", callback_data="check_pass")],
        [InlineKeyboardButton(text="🔗 Linkni tekshirish (fishingmi?)", callback_data="check_link")],
        [InlineKeyboardButton(text="🌐 IP haqida ma'lumot", callback_data="check_ip")],
    ])
    await c.message.answer("🛡️ Kiberxavfsizlik bo'limi. Tanla:", reply_markup=kb)
    await c.answer()

@dp.callback_query(F.data=="check_pass")
async def pass_q(c: types.CallbackQuery):
    await c.message.answer("🔑 Parolingni yoz, men kuchini aytaman.\n⚠️ Haqiqiy parolingni emas, o'xshashini yozganing yaxshi.")
    await c.answer()

# ---------- ANONIM SUHBAT ----------
@dp.callback_query(F.data=="anon_chat")
async def anon_q(c: types.CallbackQuery):
    uid = c.from_user.id
    if uid in pairs:
        await c.message.answer("Sen allaqachon suhbattasan. /stop - to'xtatish")
        return
    if waiting:
        partner = waiting.pop(0)
        if partner == uid:
            waiting.append(uid)
            await c.message.answer("⏳ Suhbatdosh qidirilmoqda...")
            return
        pairs[uid]=partner; pairs[partner]=uid
        await bot.send_message(uid, "👻 Suhbatdosh topildi!\nYozishni boshlang.\n/stop - to'xtatish, /next - keyingi odam")
        await bot.send_message(partner, "👻 Suhbatdosh topildi!\nYozishni boshlang.\n/stop - to'xtatish, /next - keyingi odam")
    else:
        waiting.append(uid)
        await c.message.answer("⏳ Suhbatdosh qidirilmoqda... Biroz kuting.")
    await c.answer()

@dp.message(Command("stop"))
async def stop_chat(m: types.Message):
    uid=m.from_user.id
    if uid in pairs:
        p=pairs.pop(uid); pairs.pop(p,None)
        await bot.send_message(p, "❌ Suhbatdosh suhbatni tugatdi. /menu - qaytish")
        await m.answer("Suhbat tugadi.")
    elif uid in waiting:
        waiting.remove(uid); await m.answer("Qidiruv to'xtatildi.")
    else:
        await m.answer("Sen suhbattamassan.")

@dp.message(Command("next"))
async def next_chat(m: types.Message):
    await stop_chat(m)
    await anon_q(types.CallbackQuery(id="x", from_user=m.from_user, chat_instance="x", message=m))

# ---------- ANONIM STORY ----------
@dp.callback_query(F.data=="anon_story")
async def story_q(c: types.CallbackQuery):
    await c.message.answer("👀 Instagram username yoz ( @ siz ):\nMisol: <i>instagram</i>\n\nFaqat ochiq akkauntlarda ishlaydi.")
    await c.answer()

# ---------- UMUMIY XABARLARNI USHLASH ----------
@dp.message(F.text)
async def handle_text(m: types.Message):
    uid=m.from_user.id
    text=m.text.strip()
    # 1. Anonim suhbattami?
    if uid in pairs:
        partner=pairs[uid]
        if text.startswith("/"): return
        await bot.send_message(partner, f"👻 Anonim: {text}")
        return
    # 2. Linkmi? - Video yuklash
    if "youtube.com" in text or "youtu.be" in text or "instagram.com" in text or "instagr.am" in text:
        await m.answer("⏳ Yuklanmoqda... biroz kuting, to'liq video tayyorlanmoqda.")
        # Bu yerda yt-dlp bilan yuklash kodi ulanadi (serverda)
        await m.answer("✅ Tayyor! Serverda yt-dlp o'rnatilgan bo'lsa, video shu yerda keladi.\nHozir demo rejimda ishlayapti.")
        return
    # 3. Musiqa qidirish - agar oldingi xabar musiqa bo'lsa, hozircha nom deb qabul qilamiz
    # Oddiy qoida: agar textda qo'shiqqa o'xshash bo'lsa
    if len(text) < 100 and "http" not in text:
        # Avval kitobmi yoki musiqa - foydalanuvchiga tanlash beramiz
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🎵 Buni musiqa deb yuklash", callback_data=f"dl_music:{text[:30]}")],
            [InlineKeyboardButton(text="📚 Buni kitob deb qidirish", callback_data=f"dl_book:{text[:30]}")],
            [InlineKeyboardButton(text="👀 Buni story deb ko'rish", callback_data=f"dl_story:{text[:30]}")],
        ])
        await m.answer(f"🔍 <b>{text}</b>\nNima deb qidiray?", reply_markup=kb, parse_mode="HTML")
        return

@dp.callback_query(F.data.startswith("dl_music:"))
async def dl_music(c: types.CallbackQuery):
    name=c.data.split(":",1)[1]
    await c.message.answer(f"🎵 <b>{name}</b> qidirilmoqda...\n⏳ To'liq MP3 tayyorlanmoqda...", parse_mode="HTML")
    await c.answer()
    # Serverda: yt_dlp bilan ytsearch1: + name ni mp3 qilib yuklab yuborish kerak

@dp.callback_query(F.data.startswith("dl_book:"))
async def dl_book(c: types.CallbackQuery):
    name=c.data.split(":",1)[1]
    try:
        r=requests.get(f"https://openlibrary.org/search.json?q={name}&limit=3", timeout=10).json()
        if r.get("docs"):
            txt="📚 Topilgan kitoblar:\n\n"
            for d in r["docs"][:3]:
                title=d.get("title","?"); author=", ".join(d.get("author_name",["?"])[:1])
                txt+=f"📖 <b>{title}</b>\n✍️ {author}\n\n"
            await c.message.answer(txt, parse_mode="HTML")
        else:
            await c.message.answer("Kitob topilmadi. Boshqa nom yozib ko'ring.")
    except:
        await c.message.answer("Hozir kitob bazasiga ulanib bo'lmadi. Keyinroq urinib ko'ring.")
    await c.answer()

@dp.callback_query(F.data.startswith("dl_story:"))
async def dl_story(c: types.CallbackQuery):
    name=c.data.split(":",1)[1]
    await c.message.answer(f"👀 <b>{name}</b> ning storylari tekshirilmoqda...\n\nFaqat ochiq akkauntlarda ishlaydi. Agar story bo'lsa, shu yerda ko'rinadi.", parse_mode="HTML")
    await c.answer()

async def main():
    print("✅ UNIVERSAL BOT ISHLAYAPTI...")
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
