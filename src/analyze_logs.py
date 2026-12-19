with open("data/raw/logs.txt", "r") as f:
    failed = 0
    for line in f:
        parts = line.strip().split()
        if parts[2] == "LOGIN_FAILED":
            failed += 1
    print(f"Total failed logins {failed}")
        
