import asyncio
import websockets

# Множество для хранения всех подключенных клиентов
connected_clients = set()

async def handler(websocket):
    # В новых версиях websockets path не передается отдельным аргументом
    connected_clients.add(websocket)
    print(f"[+] Клиент подключен. Всего в чате: {len(connected_clients)}")
    try:
        async for message in websocket:
            print(f"[СООБЩЕНИЕ]: {message}")
            # Пересылаем сообщение всем, КРОМЕ отправителя
            for client in connected_clients:
                if client != websocket:
                    await client.send(message)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # Удаляем клиента при отключении
        connected_clients.remove(websocket)
        print(f"[-] Клиент отключен. Осталось: {len(connected_clients)}")

async def main():
    # Запускаем сервер на localhost, порт 8765
    async with websockets.serve(handler, "localhost", 8765):
        print("Сервер чата запущен на ws://localhost:8765")
        await asyncio.Future()  # Бесконечный цикл (работает вечно)

if __name__ == "__main__":
    asyncio.run(main())