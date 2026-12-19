import random
from datetime import datetime, timedelta

users = ["alice", "bob", "carol"]
ips = ["192.168.1.24", "10.0.0.7", "172.16.0.5"]
events = ["LOGIN_SUCCESS", "LOGIN_FAILED"]
current = datetime(2026, 12, 18, 8, 0, 0)
with open("data/raw/logs.txt", "w") as f:
    for i in range(100):
        current += timedelta(seconds = random.randint(1, 300)) 
        user = random.choice(users)
        event = random.choice(events)
        ip = random.choice(ips)
        f.write(f"{current} {event} user={user} ip={ip}\n")

