import os
import asyncio
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
API_KEY = os.environ["TWELVE_DATA_API_KEY"]

def get_gold_data():
    url = "https://api.twelvedata.com/quote"
    params = {
        "symbol": "XAU/USD",
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=20)
    data = response.json()

    if "close" not in data:
        return None, data.get("message", "د معلوماتو ترلاسه کول ناکام شول")

    price = float(data["close"])
    change = float(data.get("change", 0))
    percent = float(data.get("percent_change", 0))

    return {
        "price": price,
        "change": change,
        "percent": percent
    }, None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟡 GoldSMC Analysis Bot\n\n"
        "/gold - د طلا تازه معلومات\n"
        "/smc - د SMC زده کړه"
    )

async def gold(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data, error = await asyncio.to_thread(get_gold_data)

        if error:
            await update.message.reply_text(f"⚠️ ستونزه: {error}")
            return

        direction = "پورته حرکت 📈" if data["change"] > 0 else (
            "ښکته حرکت 📉" if data["change"] < 0 else "تقریباً بې‌بدلونه"
        )

        message = (
            "🟡 XAU/USD د طلا راپور\n\n"
            f"💰 اوسنی قیمت: {data['price']}\n"
            f"📊 بدلون: {data['change']}\n"
            f"📈 سلنه: {data['percent']:.2f}%\n"
            f"🧭 د ورځې حرکت: {direction}\n\n"
            "دا یوازې د قیمت د حرکت معلومات دي، "
            "نه د Buy/Sell سپارښتنه او نه د راتلونکي تضمین."
        )

        await update.message.reply_text(message)

    except Exception as e:
        await update.message.reply_text("⚠️ د معلوماتو په ترلاسه کولو کې ستونزه ده.")

async def smc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 Gold SMC Learning\n\n"
        "1H: عمومي جوړښت\n"
        "5M: Liquidity او POI\n"
        "1M: BOS او FVG\n\n"
        "دا تعلیمي مفاهیم دي."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - پیل\n"
        "/gold - د طلا قیمت\n"
        "/smc - د SMC زده کړه\n"
        "/help - لارښود"
    )

async def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gold", gold))
    app.add_handler(CommandHandler("smc", smc))
    app.add_handler(CommandHandler("help", help_command))

    await app.initialize()
    await app.start()

    host = os.environ["RENDER_EXTERNAL_HOSTNAME"]
    port = int(os.environ.get("PORT", "10000"))

    await app.updater.start_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=BOT_TOKEN,
        webhook_url=f"https://{host}/{BOT_TOKEN}"
    )

    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main()) 
