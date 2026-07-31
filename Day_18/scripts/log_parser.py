import re

with open("Day_18/data/server_logs.txt") as file:
    logs = file.readlines()

timestamp = r'\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}'
level = r'INFO|ERROR|WARNING'
ip = r'(?:\d{1,3}\.){3}\d{1,3}'

for log in logs:

    time = re.search(timestamp, log)

    log_level = re.search(level, log)

    ip_address = re.search(ip, log)

    print("="*50)

    print("Timestamp :", time.group() if time else None)

    print("Level :", log_level.group() if log_level else None)

    print("IP :", ip_address.group() if ip_address else "N/A")