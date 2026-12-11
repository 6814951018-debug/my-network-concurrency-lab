import threading
import requests
import random
import time

URL = "http://localhost:5000/button_click"
BUTTONS = ["A", "B", "C"]

def simulate_user(user_id):
    for _ in range(5):  # จำลองการคลิก 5 ครั้งต่อผู้ใช้
        button = random.choice(BUTTONS)
        try:
            response = requests.post(URL, data={"button": button})
            print(f"User {user_id} clicked Button {button} -> Status: {response.status_code}")
        except Exception as e:
            print(f"User {user_id} error: {e}")
        time.sleep(random.uniform(0.1, 0.5))

threads = []
for i in range(1, 6):  # จำลองผู้ใช้งาน 5 คนพร้อมกัน
    t = threading.Thread(target=simulate_user, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All simulated users finished.")