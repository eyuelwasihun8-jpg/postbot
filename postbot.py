import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler
from fastapi import FastAPI
import uvicorn
import threading

# -------------------------
# Environment variables
# -------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = int(os.getenv("GROUP_CHAT_ID"))
IMAGE_PATH = "photo1.jpg"

CAPTION_TEXT = """
ማንኛውንም አዲስ እና ያገለገሉ ስልኮች እንገዛለን — ያነጋግሩን

መላክ ያለባችሁ ዝርዝር፦
• ፎቶ
• ስቶሬጅ
• ራም
• ያገለገለበት ጊዜ
• ያሰቡት ዋጋ
• ማንኛውም መታወቅ ያለበት ጉዳይ

📩 Contact Us
Inbox: @keepwalkinn | @psmarket123
📞 Call: 0941709429
"""

# -------------------------
# Telegram Bot Functions
# -------------------------
async def hourly_post(context: ContextTypes.DEFAULT_TYPE):
    try:
        with open(IMAGE_PATH, "rb") as img:
            await context.bot.send_photo(
                chat_id=GROUP_CHAT_ID,
                photo=img,
                caption=CAPTION_TEXT
            )
        print("✅ Posted successfully!")
    except Exception as e:
        print("Error posting:", e)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Bot activated.\nPosting image + text every hour."
    )

    context.job_queue.run_repeating(
        hourly_post,
        interval=3600,  # 1 hour
        first=0
    )

# -------------------------
# FastAPI Web Server (for uptime)
# -------------------------
app_server = FastAPI()

@app_server.get("/")
async def home():
    return {"status": "Bot is running!"}

def run_web_server():
    uvicorn.run(app_server, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))

# -------------------------
# Run Bot and Web Server
# -------------------------
def main():
    # Start web server in separate thread
    threading.Thread(target=run_web_server).start()

    # Start Telegram bot
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
