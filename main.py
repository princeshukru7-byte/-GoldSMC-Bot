import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to GoldSMC AI! 🟡\n\n"
        "د طلا د زده کړې بوټ\n"
        "/smc - د SMC تشریح\n"
        "/help - لارښود"
    )

async def smc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Gold SMC Learning\n\n"
        "1H: د عمومي بازار لوری زده کړه.\n"
        "5M: Liquidity Sweep او POI وپېژنه.\n"
        "1M: BOS او FVG د زده کړې لپاره مطالعه کړه.\n\n"
        "دا تعلیمي معلومات دي، د معاملې سیګنال نه دی."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "د کارولو لارښود:\n/start - پیل\n/smc - د SMC زده کړه"
    )

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("smc", smc))
    app.add_handler(CommandHandler("help", help_command))
    app.run_polling()

if __name__ == "__main__":
    main() 
