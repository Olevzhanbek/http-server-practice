import socket
import threading
import time
from datetime import datetime

HOST = '127.0.0.1'
PORT = 8080


def handle_client(client_socket, thread_id):
    print(f"[Thread-{thread_id}] 📥 Подключился клиент {client_socket.getpeername()}")
    time.sleep(10)  # Имитация нагрузки
    response_body = f"Hello from Thread-{thread_id}!\nTime: {datetime.now().strftime('%H:%M:%S')}"
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/plain; charset=utf-8\r\n"
        f"Content-Length: {len(response_body.encode('utf-8'))}\r\n"
        "Connection: close\r\n"
        "\r\n"
        f"{response_body}"
    )
    client_socket.sendall(response.encode('utf-8'))
    print(f"[Thread-{thread_id}] ✅ Ответ отправлен")
    client_socket.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"✅ Сервер запущен на http://{HOST}:{PORT}")
    print("⚡ Ожидание подключений... (Ctrl+C для остановки)")

    thread_id = 0
    try:
        while True:
            client_socket, addr = server.accept()
            thread_id += 1
            t = threading.Thread(target=handle_client, args=(client_socket, thread_id), daemon=True)
            t.start()
            print(f"[Main] 🧵 Запущен поток #{thread_id}")
    except KeyboardInterrupt:
        print("\n🛑 Сервер остановлен")
    finally:
        server.close()


if __name__ == "__main__":
    start_server()