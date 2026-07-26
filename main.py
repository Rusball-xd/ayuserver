from telethon import *
import os
from dotenv import load_dotenv
load_dotenv()

# Твои данные из my.telegram.org
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
# Создаем клиент (файл 'my_session.session' сохранит авторизацию)
client = TelegramClient('my_session', api_id, api_hash)

async def main():
    # При первом запуске попросит номер телефона и код из ТГ
    await client.start() 
    
    # Отправляем сообщение в "Избранное" (самому себе)
    async for dialog in client.iter_dialogs():
        print(f"{dialog.id}, {dialog.title}")    
    # Читаем последние 5 сообщений из чата
    messages = await client.get_messages(8943671682, limit=None)
    print(type(messages))
    #print(messages)
    for msg in messages:
        print(msg.id)          # 10471
        print(msg.message)     # текст или '' (пусто)
        print(msg.date)        # дата


with client:
    client.loop.run_until_complete(main())