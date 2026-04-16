from telethon import TelegramClient, events
import asyncio
import random

# 🔐 SUAS CREDENCIAIS
api_id = 37967480
api_hash = '65fd82cf905e336479b128164fde45ba'

# 📌 GRUPOS
GRUPO_ORIGEM = '-1002177664248'
GRUPO_DESTINO = '-5297174303'

# ⏱️ DELAY HUMANO
DELAY_MIN = 5
DELAY_MAX = 12

fila = asyncio.Queue()

client = TelegramClient('sessao', api_id, api_hash)

# 🎧 CAPTURA MENSAGENS
@client.on(events.NewMessage(chats=GRUPO_ORIGEM))
async def handler(event):
    await fila.put(event.message)

# 🚚 PROCESSA COM DELAY
async def worker():
    while True:
        msg = await fila.get()

        delay = random.randint(DELAY_MIN, DELAY_MAX)
        print(f"Aguardando {delay}s...")
        await asyncio.sleep(delay)

        try:
            if msg.media:
                # envia mídia + texto (legenda)
                await client.send_file(
                    GRUPO_DESTINO,
                    msg.media,
                    caption=msg.text or ""
                )
            else:
                # envia só texto
                if msg.text:
                    await client.send_message(
                        GRUPO_DESTINO,
                        msg.text
                    )

            print("Mensagem enviada (sem encaminhar)")

        except Exception as e:
            print("Erro:", e)

        fila.task_done()

# 🚀 INICIAR
async def main():
    await client.start()
    print("Bot rodando...")

    asyncio.create_task(worker())

    await client.run_until_disconnected()

asyncio.run(main())