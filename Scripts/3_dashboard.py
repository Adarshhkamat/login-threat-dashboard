import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/logins_clean.csv", parse_dates=["login_time"])
failed = df[df.status == "failed"]
fig, ax = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle(f"Login Threat Dashboard (synthetic data) | Logins: {len(df):,} | Failed: {len(failed):,}", fontsize=15)

failed.groupby(failed.login_time.dt.day).size().plot(ax=ax[0, 0], marker="o", title="Failed logins per day (Nov 2026)")
df.groupby([df.login_time.dt.hour, "status"]).size().unstack(fill_value=0).reindex(range(24), fill_value=0).plot.bar(stacked=True, ax=ax[0, 1], title="Logins by hour of day")
failed.username.value_counts().head(8).sort_values().plot.barh(ax=ax[1, 0], title="Accounts with most failures")
failed.ip_address.value_counts().head(8).sort_values().plot.barh(ax=ax[1, 1], title="IPs with most failures")
for a in ax.flat:
    a.set_xlabel("")
    a.set_ylabel("")
plt.tight_layout()
plt.savefig("outputs/dashboard.png", dpi=130)
