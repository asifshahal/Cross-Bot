import asyncio
from telegram.ext import ApplicationBuilder, CommandHandler
from config import BOT_TOKEN, SCAN_INTERVAL
from scanner import scan_and_alert

CHAT_ID = None

async def start(update, context):
    global CHAT_ID
    CHAT_ID = update.effective_chat.id
    await update.message.reply_text("✅ Cross Bot Activated")

async def background_scanner(app):
    while True:
        if CHAT_ID:
            await scan_and_alert(app.bot, CHAT_ID)
        await asyncio.sleep(SCAN_INTERVAL)

async def post_init(app):
    # Start background task once bot is fully initialized
    asyncio.create_task(background_scanner(app))


from data import fetch_data
from indicators import find_last_cross
from config import SHORT_MA, LONG_MA, TIMEFRAME

async def last_signal(update, context):
    if not context.args:
        await update.message.reply_text("Usage: /last BTCUSDT")
        return

    symbol = context.args[0].upper()

    try:
        df = fetch_data(symbol, TIMEFRAME)
    except:
        await update.message.reply_text("Invalid symbol or data fetch error.")
        return

    result = find_last_cross(df, SHORT_MA, LONG_MA)

    if not result:
        await update.message.reply_text(
            f"📊 {symbol}\n\nNo Golden or Death Cross found."
        )
        return

    signal = "🟢 Golden Cross" if result["type"] == "GOLDEN" else "🔴 Death Cross"
    date = result["time"].strftime("%Y-%m-%d")

    await update.message.reply_text(
        f"📊 {symbol}\n\n"
        f"{signal}\n"
        f"📅 Date: {date}\n"
        f"⏱ Timeframe: {TIMEFRAME}\n"
        f"MA: {SHORT_MA}/{LONG_MA}"
    )


def main():
    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .post_init(post_init)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("last", last_signal))



    # PTB owns the event loop
    app.run_polling()

if __name__ == "__main__":
    main()


