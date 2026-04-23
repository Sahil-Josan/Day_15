import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"E:\Data Analytics work\VS code work\day15\daily_registrations.csv",
    parse_dates=['Date'],
    index_col='Date',dayfirst=True
)

# 🔥 Fix: Ensure datetime index
df.index = pd.to_datetime(df.index)
# Moving Average
df["7Day_MA"] = df["Registrations"].rolling(window=7).mean()

# Forecast
last_ma_value = df["7Day_MA"].iloc[-1]

# Day of Week
df['DayOfWeek'] = df.index.day_name()

# Grouping
avg_by_day = df.groupby('DayOfWeek')['Registrations'].mean().reindex([
    'Monday', 'Tuesday', 'Wednesday', 'Thursday',
    'Friday', 'Saturday', 'Sunday'
])

print("Average Sign-ups by Day:")
print(avg_by_day)