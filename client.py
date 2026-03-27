import requests
import threading
import time
from datetime import datetime

SERVER_URL = "http://127.0.0.1:8080"

def send_request(req_id):
    start = time.time()
    print(f"[{req_id}] 📤 {datetime.now().strftime('%H:%M:%S')} - Отправка...")
    try:
        resp = requests.get(SERVER_URL, timeout=30)
        elapsed = time.time() - start
        print(f"[{req_id}] ✅ {datetime.now().strftime('%H:%M:%S')} - Ответ за {elapsed:.2f}с: {resp.text.strip()}")
    except Exception as e:
        print(f"[{req_id}] ❌ Ошибка: {e}")

def run_tests(n=5):
    print(f"\n🚀 Запуск {n} параллельных запросов к {SERVER_URL}\n")
    threads = []
    for i in range(n):
        t = threading.Thread(target=send_request, args=(f"Req-{i+1}",))
        t.start()
        threads.append(t)
        time.sleep(0.1)
    for t in threads:
        t.join()
    print("\n🏁 Все запросы завершены")

if __name__ == "__main__":
    run_tests(10)