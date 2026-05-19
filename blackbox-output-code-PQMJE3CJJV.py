from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler
import json
import os

TOKEN = "8805061365:AAEYeRboeLW7vDU8IdvCbzjQx6Ra37Gog0A"
USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("👥 عرض المستخدمين", callback_data="list_users")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🤖 بوت إدارة المستخدمين\n\nمرحباً! اختر:",
        reply_markup=reply_markup
    )

async def add_user_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        args = context.args
        if len(args) < 2:
            await update.message.reply_text("➕ /add @اسم 3\n3=ثلاثية 4=رباعية")
            return
        
        username = args[0].replace("@", "")
        role = int(args[1])
        
        if role not in [3, 4]:
            await update.message.reply_text("❌ 3 أو 4 فقط!")
            return
        
        users = load_users()
        user_id = str(update.message.from_user.id)
        
        users[user_id] = {"username": username, "role": role, "status": "active"}
        save_users(users)
        
        role_name = "رباعية ✅" if role == 4 else "ثلاثية ✅"
        await update.message.reply_text(f"✅ تم إضافة @{username}\nالصلاحيات: {role_name}")
        
    except:
        await update.message.reply_text("❌ خطأ! /add @username 3")

async def list_users_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = load_users()
    if not users:
        await update.message.reply_text("❌ لا يوجد مستخدمون")
        return
    
    text = "👥 المستخدمين:\n\n"
    for user_id, data in users.items():
        role = "رباعية 🌟" if data['role'] == 4 else "ثلاثية"
        text += f"• @{data['username']} - {role}\n"
    
    await update.message.reply_text(text)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    users = load_users()
    if not users:
        await query.message.edit_text("❌ لا يوجد مستخدمون")
        return
    
    text = "👥 المستخدمين:\n\n"
    for uid, data in users.items():
        role = "رباعية" if data['role'] == 4 else "ثلاثية"
        text += f"• @{data['username']} - {role}\n"
    
    await query.message.edit_text(text)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("add", add_user_command))
    app.add_handler(CommandHandler("list", list_users_command))
    app.add_handler(CallbackQueryHandler(button_callback))
    print("🤖 البوت يعمل!")
    app.run_polling()

if __name__ == "__main__":
    main()