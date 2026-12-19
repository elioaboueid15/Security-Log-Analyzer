with open("data/raw/logs.txt", "r") as f:
    failed = 0
    counts = {"user=alice": 0, "user=bob": 0, "user=carol": 0}
    for line in f:
        parts = line.strip().split()
        if parts[2] == "LOGIN_FAILED":
            failed += 1
            counts[parts[3]] += 1
    print(counts)
    print(f"Total failed logins {failed}")
        
