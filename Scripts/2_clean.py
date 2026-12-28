import pandas as pd

df = pd.read_csv("data/logins.csv", parse_dates=["login_time"])
raw = len(df)
df["status"] = df["status"].str.lower()

# Sort so a row with a city comes before its copy with a blank city, then de-duplicate
df = df.sort_values(["login_time", "username", "ip_address", "city"], na_position="last")
df = df.drop_duplicates(subset=["login_time", "username", "ip_address", "status"])
df["city"] = df["city"].fillna("Not recorded")

df.to_csv("data/logins_clean.csv", index=False)
print(f"Raw rows: {raw} | Clean rows: {len(df)} | Duplicates removed: {raw - len(df)}")
