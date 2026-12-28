import random
from datetime import datetime, timedelta
import pandas as pd

random.seed(42)
users = [f"user{i:02d}" for i in range(1, 51)]
cities = ["Delhi", "Mumbai", "Bengaluru", "Pune", "Kolkata"]
home = {u: (random.choice(cities), f"10.0.{i}.{random.randint(2, 250)}")
        for i, u in enumerate(users)}
start = datetime(2026, 11, 1)
rows = []

def add(time, user, ip, city, status):
    rows.append((time, user, ip, city, status))

def when(low, high):
    return start + timedelta(days=random.randrange(30), hours=random.randint(low, high),
                             minutes=random.randrange(60), seconds=random.randrange(60))

# normal office-hour logins
for _ in range(5000):
    u = random.choice(users)
    city, ip = home[u]
    add(when(8, 19), u, ip, city, "success" if random.random() > 0.05 else "failed")

# attack 1: brute force on one account
t = when(1, 3)
for i in range(60):
    add(t + timedelta(seconds=10 * i), "user07", "203.0.113.10", "Unknown", "failed")
add(t + timedelta(seconds=600), "user07", "203.0.113.10", "Unknown", "success")

# attack 2: one IP tries many accounts
t = when(2, 4)
for i, u in enumerate(users[:30]):
    add(t + timedelta(seconds=20 * i), u, "198.51.100.25", "Unknown", "failed")

# attack 3: night logins from a new location
for _ in range(8):
    add(when(0, 4), "user23", "192.0.2.77", "Unknown", "success")

# messy rows to clean later
rows += random.sample(rows, 100)
df = pd.DataFrame(rows, columns=["login_time", "username", "ip_address", "city", "status"])
for i in random.sample(range(len(df)), 80):
    df.loc[i, "city"] = None
for i in random.sample(range(len(df)), 80):
    df.loc[i, "status"] = df.loc[i, "status"].upper()

df.sample(frac=1, random_state=42).to_csv("data/logins.csv", index=False)
print(len(df), "rows saved to data/logins.csv")
