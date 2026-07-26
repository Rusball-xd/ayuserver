from telethon import *

# Твои данные из my.telegram.org
api_id = 36108404
api_hash = '932bfb352b69b6d15393062c60321fcc'

# Создаем клиент (файл 'my_session.session' сохранит авторизацию)
client = TelegramClient('my_session', api_id, api_hash)

async def main():
    # При первом запуске попросит номер телефона и код из ТГ
    await client.start() 
    
    # Отправляем сообщение в "Избранное" (самому себе)
    async for dialog in client.iter_dialogs():
        print(f"{dialog.id}, {dialog.title}")    
    # Читаем последние 5 сообщений из чата
    messages = await client.get_messages(-1003884110495, limit=None)
    print(type(messages))
    print(messages)
with client:
    client.loop.run_until_complete(main())