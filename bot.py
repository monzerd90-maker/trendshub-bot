import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

def ask_groq(prompt):
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": "أنت مساعد متخصص في تحليل الترندات. أجب دائماً باللغة العربية بشكل مختصر وواضح."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 1000
        }
    )
    return r.json()["choices"][0]["message"]["content"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎉 أهلاً بك في TrendsHub Bot!\n\n"
        "الأوامر المتاحة:\n"
        "🔥 /trends — ترندات الذكاء الاصطناعي اليوم\n"
        "📱 /shorts — أفكار YouTube Shorts\n"
        "👥 /accounts — أبرز الحسابات\n"
        "✍️ /tweet — اكتب موضوع وأكتب لك تغريدة\n\n"
        "مثال: /tweet الذكاء الاصطناعي في التعليم"
    )

async def trends(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔍 جاري البحث...")
    topic = " ".join(context.args) if context.args else "الذكاء الاصطناعي"
    result = ask_groq(f"أعطني 5 ترندات حالية على Twitter/X في مجال {topic}. اكتبها كقائمة مرقمة باللغة العربية.")
    await update.message.reply_text(f"🔥 ترندات {topic}:\n\n{result}")

async def shorts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔍 جاري البحث...")
    topic = " ".join(context.args) if context.args else "الذكاء الاصطناعي"
    result = ask_groq(f"أعطني 5 أفكار لـ YouTube Shorts في مجال {topic} تناسب المحتوى العربي. اكتبها كقائمة مرقمة.")
    await update.message.reply_text(f"▶️ أفكار Shorts لـ {topic}:\n\n{result}")

async def accounts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔍 جاري البحث...")
    topic = " ".join(context.args) if context.args else "الذكاء الاصطناعي"
    result = ask_groq(f"أعطني 5 من أبرز حسابات Twitter في مجال {topic} مع وصف مختصر لكل حساب.")
    await update.message.reply_text(f"👥 أبرز حسابات {topic}:\n\n{result}")

async def tweet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("اكتب موضوع بعد الأمر\nمثال: /tweet الذكاء الاصطناعي في التعليم")
        return
    topic = " ".join(context.args)
    await update.message.reply_text("✍️ جاري كتابة التغريدة...")
    result = ask_groq(f"اكتب تغريدة احترافية باللغة العربية عن: {topic}. التغريدة يجب أن تكون جذابة وأقل من 280 حرف وتحتوي على هاشتاقات مناسبة.")
    await update.message.reply_text(f"✍️ تغريدتك جاهزة:\n\n{result}")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text("🔍 جاري المعالجة...")
    result = ask_groq(text)
    await update.message.reply_text(result)

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("trends", trends))
    app.add_handler(CommandHandler("shorts", shorts))
    app.add_handler(CommandHandler("accounts", accounts))
    app.add_handler(CommandHandler("tweet", tweet))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("البوت شغال! ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
