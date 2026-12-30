import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟡 GoldSMC Learning Bot\n\n"
        "د طلا د زده کړې بوټ\n"
        "/smc - د SMC زده کړه\n"
        "/help - لارښود"
    )

async def smc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Gold SMC Learning\n\n"
        "1H: د بازار عمومي جوړښت\n"
        "5M: Liquidity Sweep او POI\n"
        "1M: BOS او FVG\n\n"
        "دا تعلیمي معلومات دي، د حقیقي معاملې سیګنال نه دي."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - پیل\n"
        "/smc - د SMC زده کړه\n"
        "/help - لارښود"
    )

async def main():
    token = os.environ["BOT_TOKEN"]
    host = os.environ["RENDER_EXTERNAL_HOSTNAME"]
    port = int(os.environ.get("PORT", "10000"))

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("smc", smc))
    app.add_handler(CommandHandler("help", help_command))

    await app.initialize()
    await app.start()

    await app.updater.start_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=token,
        webhook_url=f"https://{host}/{token}"
    )

    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main()) 
