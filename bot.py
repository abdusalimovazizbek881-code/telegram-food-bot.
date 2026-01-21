from aiogram import Bot, Dispatcher, executor, types

# 1️⃣ BotFather'dan olgan tokeningizni қўйинг
TOKEN = "8475598865:AAH2Oz7oOS-A4esLK_8sXxey_bFIEoPbjmM"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# 2️⃣ Menu: milliy taomlar va rasm + narx
menu = {
    "Asosiy taomlar": [
        {"name": "Osh", "price": "25 000 so'm", "photo": "https://i.imgur.com/xxxx1.jpg"},
        {"name": "Manti", "price": "20 000 so'm", "photo": "https://i.imgur.com/xxxx2.jpg"},
        {"name": "Taqmon", "price": "22 000 so'm", "photo": "https://i.imgur.com/xxxx3.jpg"}
    ],
    "Shurva va ovqatlar": [
        {"name": "Shurva", "price": "18 000 so'm", "photo": "https://i.imgur.com/xxxx4.jpg"},
        {"name": "Mastava", "price": "19 000 so'm", "photo": "https://i.imgur.com/xxxx5.jpg"}
    ],
    "Shirinliklar": [
        {"name": "Halva", "price": "12 000 so'm", "photo": "https://i.imgur.com/xxxx6.jpg"},
        {"name": "Chak-chak", "price": "15 000 so'm", "photo": "https://i.imgur.com/xxxx7.jpg"}
    ],
    "Ichimliklar": [
        {"name": "Coca-Cola", "price": "10 000 so'm", "photo": "https://i.imgur.com/xxxx8.jpg"},
        {"name": "Fanta", "price": "10 000 so'm", "photo": "https://i.imgur.com/xxxx9.jpg"}
    ]
}

# 3️⃣ /start komandasi
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    kb = types.InlineKeyboardMarkup(row_width=2)
    for category in menu:
        kb.add(types.InlineKeyboardButton(text=category, callback_data=f"cat_{category}"))
    await message.answer("Assalomu alaykum! Bo'limni tanlang 👇", reply_markup=kb)

# 4️⃣ Callback handler
@dp.callback_query_handler(lambda c: c.data.startswith("cat_") or c.data.startswith("order_"))
async def callback_handler(callback_query: types.CallbackQuery):
    data = callback_query.data

    # Kategoriya tanlansa
    if data.startswith("cat_"):
        category = data[4:]
        for item in menu[category]:
            await bot.send_photo(
                callback_query.message.chat.id,
                photo=item['photo'],
                caption=f"{item['name']} - {item['price']}",
                reply_markup=types.InlineKeyboardMarkup().add(
                    types.InlineKeyboardButton(text="Buyurtma berish", callback_data=f"order_{category}_{item['name']}")
                )
            )
        kb_back = types.InlineKeyboardMarkup().add(
            types.InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")
        )
        await bot.send_message(callback_query.message.chat.id, "Orqaga qaytish:", reply_markup=kb_back)

    # Buyurtma tugmasi bosilsa
    elif data.startswith("order_"):
        _, category, name = data.split("_", 2)
        await bot.answer_callback_query(callback_query.id, text=f"✅ Buyurtma qabul qilindi: {name}")
        await bot.send_message(callback_query.message.chat.id, f"✅ Siz buyurtma berdingiz: {name}")

    # Orqaga
    elif data == "back":
        kb = types.InlineKeyboardMarkup(row_width=2)
        for category in menu:
            kb.add(types.InlineKeyboardButton(text=category, callback_data=f"cat_{category}"))
        await bot.send_message(callback_query.message.chat.id, "Asosiy bo'lim:", reply_markup=kb)

# 5️⃣ Botni ishga tushirish
if __name__ == "__main__":
    executor.start_polling(bot)
