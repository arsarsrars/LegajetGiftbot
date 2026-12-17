import os
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
OWNER = "legajeto"
FILE = "gifts.json"

def load():
try:
with open(FILE, encoding="utf-8") as f:
return json.load(f)
except:
return []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
keyboard = [[InlineKeyboardButton("🎁 Посмотреть подарки", callback_data="gifts")]]
await update.message.reply_text(
"🎁 Добро пожаловать в Gift Collector!\n\n"
"Здесь можно посмотреть подарки и отправить подарок владельцу @legajeto.",
reply_markup=InlineKeyboardMarkup(keyboard)
)

async def gifts(update: Update, context: ContextTypes.DEFAULT_TYPE):
query = update.callback_query
await query.answer()
items = load()

if not items:
    await query.message.reply_text("Подарки пока не добавлены.")
    return

for item in items:
    keyboard = [
        [InlineKeyboardButton("🔗 Открыть NFT", url=item["url"])],
        [InlineKeyboardButton("🎁 Отправить владельцу", url="https://t.me/legajeto")]
    ]
    await query.message.reply_text(
        f"🎁 {item['name']}\nЦена: {item['price']}\n\n"
        "Перед отправкой проверь получателя и подтверди действие в Telegram.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
if update.effective_user.username != OWNER:
return
try:
name, price, url = " ".join(context.args).split("|")
items = load()
items.append({"name": name.strip(), "price": price.strip(), "url": url.strip()})
with open(FILE, "w", encoding="utf-8") as f:
json.dump(items, f, ensure_ascii=False, indent=2)
await update.message.reply_text("Подарок добавлен!")
except:
await update.message.reply_text(
"Формат:\n/add Название | 500 Stars | https://t.me/nft/..."
)

def main():
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("add", add))
app.add_handler(CallbackQueryHandler(gifts, pattern="^gifts$"))
app.run_polling()

if name == "main":
main()
