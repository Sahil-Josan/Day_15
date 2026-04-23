import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"E:\Data Analytics work\VS code work\day15\daily_registrations.csv"
            ,parse_dates=['Date'])


df.set_index("Date", inplace=True)

df["7Day_MA"] = df["Registrations"].rolling(window=7).mean()

last_ma_value = df["7Day_MA"].iloc[-1]
print(f"Forecasted registrations for tomorrow: {last_ma_value:.2f}")

plt.figure(figsize=(12, 6))
plt.plot(df['Registrations'], label='Actual Daily Signups', alpha=0.3)
plt.plot(df['7Day_MA'], label='7-Day Moving Average', color='red',linewidth=2)
plt.title('MeetMux Growth Trend Analysis')
plt.legend()
plt.show()

