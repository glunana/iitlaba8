from fluent import sender
from fluent import event
import time

sender.setup('myapp', host='127.0.0.1', port=24224)

print("Запуск генерації логів...")

events_to_log = [
    {"user_id": 101, "username": "anastasiia_h", "action": "login", "status": "success"},
    {"user_id": 102, "username": "ivan_test", "action": "upload_file", "status": "success"},
    {"user_id": 103, "username": "unknown_user", "action": "payment", "status": "failed"}
]

for idx, data in enumerate(events_to_log, 1):
    event.Event('user_action', data)
    print(f"Відправлено лог #{idx}: {data}")
    time.sleep(2)

print("Готово!")