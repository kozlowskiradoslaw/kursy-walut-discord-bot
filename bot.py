import os 
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from api import getPrice, getHistoricalPrices, WrongDate, WrongCurrency
from charts import getChart
import validators as val
load_dotenv("http_api_key.env")
API = os.getenv("API_KEY")

class wrongParams(Exception):
    pass


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_html("<b>Dostępne komendy:</b>\nFormat daty: dd-mm-rrrr\n• <b>/pomoc</b>\n• <b>/kurs</b> {waluta}\n• <b>/wykres</b> {waluta} {data_startu} {data_końca}")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if len(context.args)!=1:
        await update.message.reply_html(f"Podano złą ilość parametrów (zobacz <b>/pomoc)</b>")
        raise wrongParams
    await update.message.reply_text(f"Aktualny kurs {context.args[0].upper()} wynosi: {getPrice(context.args[0])}PLN")
async def chart(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if len(context.args)!=3:
        await update.message.reply_html(f"Podano złą ilość parametrów (zobacz <b>/pomoc)</b>")
        raise wrongParams
    if val.date_format(context.args[1]) and val.date_format(context.args[2]):
        if context.args[1]==context.args[2]:
            await update.message.reply_text(f"Kurs z dnia {context.args[1]} waluty {context.args[0].upper()} wynosił: {getPrice(context.args[0])}PLN")
            return 0
    try:
        file_name = getChart(getHistoricalPrices(context.args[0], context.args[1], context.args[2]))
    except WrongDate:
        await update.message.reply_html(f"Błędna data (zobacz <b>/pomoc</b>)")
        raise WrongDate
    except WrongCurrency:
        await update.message.reply_html(f"Błędna waluta")
        raise WrongCurrency
    
    await update.message.reply_html(f"Wykres dla <b>{context.args[0].upper()}/PLN</b> w okresie <b>{context.args[1]}</b> do <b>{context.args[2]}</b>:")
    await update.message.reply_photo(file_name)
    os.remove(file_name)



app = ApplicationBuilder().token(API).build()

app.add_handler(CommandHandler("pomoc", help))
app.add_handler(CommandHandler("kurs", price))
app.add_handler(CommandHandler("wykres", chart))
app.run_polling()