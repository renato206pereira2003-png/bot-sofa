from telegram import ChatPermissions
from telegram.ext import ApplicationBuilder
import datetime
import os
from flask import Flask
import threading

TOKEN = os.environ.get("TOKEN")
GRUPO_ID = int(os.environ.get("GRUPO_ID"))

# Flask só pra manter o bot acordado no Render
app_flask = Flask(__name__)

@app_flask.route('/')
def home():
    return "Bot Sofá Cinematográfico 2.0 está ligado!"

def rodar_flask():
    app_flask.run(host='0.0.0.0', port=10000)

FECHADO = ChatPermissions(can_send_messages=False)
ABERTO = ChatPermissions(
    can_send_messages=True,
    can_send_media_messages=True,
    can_send_polls=True,
    can_send_other_messages=True,
    can_add_web_page_previews=True
)

async def fechar_grupo(context):
    await context.bot.set_chat_permissions(GRUPO_ID, FECHADO)

async def abrir_grupo(context):
    await context.bot.set_chat_permissions(GRUPO_ID, ABERTO)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.job_queue.run_daily(fechar_grupo, time=datetime.time(hour=23, minute=0))
    app.job_queue.run_daily(abrir_grupo, time=datetime.time(hour=7, minute=0))
    await app.run_polling()

if __name__ == "__main__":
    threading.Thread(target=rodar_flask).start()
    import asyncio
    asyncio.run(main())
