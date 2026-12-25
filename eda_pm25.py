import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/combined_data.csv")
df["time"] = pd.to_datetime(df["time"])

# Sawal 1: har ghante ka average PM2.5
hourly = df.groupby(df["time"].dt.hour)["pm2_5"].mean()
print("Sab se zyada pollution wala ghanta:", hourly.idxmax())
print("Sab se kam pollution wala ghanta:", hourly.idxmin())

# Sawal 2: WHO 24-hour limit = 15
daily = df.groupby(df["time"].dt.date)["pm2_5"].mean()
print(daily.round(1))
print("Limit se ooper din:", (daily > 15).sum(), "out of", len(daily))

hourly.plot(kind="bar", figsize=(10, 5))
plt.axhline(15, color="red", label="WHO 24h limit (reference)")
plt.title("Average PM2.5 by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("PM2.5 (µg/m³)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/pm25_by_hour.png")
plt.show()