import psutil
import time
from datetime import datetime

print("==== CPU és RAM log script")

while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"{now} | CPU: {cpu}% | RAM: {ram}%\n"

    with open("system_log.txt", "a") as file:
        file.write(log_line)

    print(log_line.strip())
    time.sleep(5)