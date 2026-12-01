import asyncio
import websockets

async def send_message(websocket):
    while True:
        # input() блокирует поток, поэтому используем run_in_executor
        loop = asyncio.get_running_loop()
        message = await loop.run_in_executor(None, input, "Введите сообщение (или 'exit'): ")
        
        if message.lower() == 'exit':
            await websocket.close()
            break
        
        await websocket.send(message)

async def receive_message(websocket):
    try:
        async for message in websocket:
            # \r очищает текущую строку ввода, чтобы сообщение не накладывалось
            print(f"\r[ВХОДЯЩЕЕ] {message}")
            print("Введите сообщение (или 'exit'): ", end="", flush=True)
    except websockets.exceptions.ConnectionClosed:
        print("\n[!] Соединение с сервером закрыто.")

async def main():
    try:
        async with websockets.connect("ws://localhost:8765") as websocket:
            print("Подключено к чату!")
            # Запускаем отправку и получение одновременно
            await asyncio.gather(
                send_message(websocket),
                receive_message(websocket)
            )
    except ConnectionRefusedError:
        print("Ошибка: Сервер не запущен или неверный адрес/порт.")

if __name__ == "__main__":
    asyncio.run(main())