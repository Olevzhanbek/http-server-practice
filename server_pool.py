import socket
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

HOST = '127.0.0.1'
PORT = 8080
MAX_WORKERS = 3

def handle_client(client_socket, client_id):
    print(f"[Worker-{client_id}] 🔄 Обработка от {client_socket.getpeername()}")
    time.sleep(10)
    body = f"Hello from Worker-{client_id}!\nTime: {datetime.now().strftime('%H:%M:%S')}"
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/plain; charset=utf-8\r\n"
        f"Content-Length: {len(body.encode('utf-8'))}\r\n"
        "Connection: close\r\n"
        "\r\n"
        f"{body}"
    )
    try:
        client_socket.sendall(response.encode('utf-8'))
        print(f"[Worker-{client_id}] ✅ Готово")
    except:
        print(f"[Worker-{client_id}] ⚠ Клиент отключился")
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(10)
    executor = ThreadPoolExecutor(max_workers=MAX_WORKERS)
    print(f"✅ Сервер с пулом ({MAX_WORKERS} workers) на http://{HOST}:{PORT}")
    cid = 0
    try:
        while True:
            client_socket, addr = server.accept()
            cid += 1
            print(f"[Main] 📥 Подключение #{cid}")
            executor.submit(handle_client, client_socket, cid)
    except KeyboardInterrupt:
        print("\n🛑 Завершение...")
    finally:
        executor.shutdown(wait=True)
        server.close()
        print("✅ Остановлен")

if __name__ == "__main__":
    start_server()