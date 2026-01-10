import asyncio
from telegram.ext import ApplicationBuilder, CommandHandler
from config import BOT_TOKEN, SCAN_INTERVAL
from scanner import scan_and_alert

CHAT_ID = None

async def start(update, context):
    global CHAT_ID
    CHAT_ID = update.effective_chat.id
    await update.message.reply_text("✅ Cross Bot Activated")

async def background_scanner(application):
    while True:
        if CHAT_ID:
            await scan_and_alert(application.bot, CHAT_ID)
        await asyncio.sleep(SCAN_INTERVAL)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    # Background task managed by PTB's loop
    app.job_queue.run_once(
        lambda _: asyncio.create_task(background_scanner(app)),
        when=0
    )

    # IMPORTANT: PTB owns the event loop
    app.run_polling()

if __name__ == "__main__":
    main()
