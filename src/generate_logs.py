import random

users = ["alice", "bob", "carol"]
ips = ["192.168.1.24", "10.0.0.7", "172.16.0.5"]
events = ["LOGIN_SUCCESS", "LOGIN_FAILED"]
for i in range(5):
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    time = f"2026-12-18 {hour:02}:{minute:02}:{second:02}"
    user = random.choice(users)
    event = random.choice(events)
    ip = random.choice(ips)
    print(f"{time} {event} user={user} ip={ip}")

