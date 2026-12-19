import random

users = ["alice", "bob", "carol"]
ips = ["192.168.1.24", "10.0.0.7", "172.16.0.5"]
events = ["LOGIN_SUCCESS", "LOGIN_FAILED"]
time = "2026-12-18 18:20:05"
for i in range(5):
    user = random.choice(users)
    event = random.choice(events)
    ip = random.choice(ips)
    print(f"{time} {event} user={user} ip={ip}")

