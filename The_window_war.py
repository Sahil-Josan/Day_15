import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"E:\Data Analytics work\VS code work\day15\daily_registrations.csv",
    parse_dates=['Date'],
    index_col='Date',dayfirst=True
)

df['3Day_MA'] = df['Registrations'].rolling(window=3).mean()
df['30Day_MA'] = df['Registrations'].rolling(window=30).mean()

plt.figure(figsize=(12,6))

plt.plot(df['Registrations'], label='Actual', alpha=0.3)
plt.plot(df['3Day_MA'], label='3-Day MA (Fast)', color='blue')
plt.plot(df['30Day_MA'], label='30-Day MA (Smooth)', color='green')

plt.title("Moving Average Comparison")
plt.show()