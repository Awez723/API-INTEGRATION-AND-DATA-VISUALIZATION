import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

API_KEY = "6adf4027d840ea21b141f5725dc07e44"
CITY = "Hyderabad"
URL = f"https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"
r = requests.get(URL)
data = r.json()
weather = data["list"]
date = []
temp = []
humidity = []
wind_speed = []

for i in weather:
    date.append(i["dt_txt"])
    temp.append(i["main"]["temp"])
    humidity.append(i["main"]["humidity"])
    wind_speed.append(i["wind"]["speed"])
# pandas:
df = pd.DataFrame(
    {
        "Date": date,
        "Temperature": temp,
        "Humidity": humidity,
        "Wind Speed": wind_speed
    }
)
print(df.head())
sns.set_style("darkgrid")

# Temperature Plot
plt.figure(figsize=(12, 6))
sns.lineplot(
    x=df['Date'],
    y=df['Temperature']
)
plt.xticks(rotation=45)
plt.title(f"Temperature forecast plot for {CITY}")
plt.tight_layout()
plt.savefig("temperature_plot.png")
plt.show()

# Humidity Plot
plt.figure(figsize=(12, 6))
sns.barplot(
    x=df["Date"][:10],
    y=df["Humidity"][:10]
)
plt.xticks(rotation=45)
plt.title(f"Forecasted humidity level for {CITY}")
plt.tight_layout()
plt.savefig("humidity_plot.png")
plt.show()

# Wind Speed Plot
plt.figure(figsize=(12, 6))
sns.lineplot(
    x="Date",
    y="Wind Speed",
    data=df,
    color="red"
)
plt.xticks(rotation=45)
plt.title(f"Weekly Wind Speed Forecast for {CITY}")
plt.tight_layout()
plt.savefig("wind_plot.png")
plt.show()
