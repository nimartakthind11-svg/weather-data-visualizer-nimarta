#NAME- NIMARTA KAUR THIND
#BATCH- BTECH CSE(DS) SEM -1
#ROLL NO- 2501420013

import pandas as pd
import matplotlib.pyplot as plt

# LOADING DATA
data = pd.read_csv("weather data.csv")

print("First 5 rows of data:")
print(data.head())

# Converting Date column to datetime
data['Date'] = pd.to_datetime(data['Date'], errors='coerce')

# Removing rows where Date is missing
data = data.dropna(subset=['Date'])

# Filling missing temperature or rainfall with 0
data['Temperature'] = data['Temperature'].fillna(0)
data['Rainfall'] = data['Rainfall'].fillna(0)

print("\nCleaned Data:")
print(data.head())


# STATISTICS DATA
print("\nBasic Statistics:")
print("Average Temperature:", data['Temperature'].mean())
print("Max Temperature:", data['Temperature'].max())
print("Total Rainfall:", data['Rainfall'].sum())


# FOR Line graph: Temperature vs Date
plt.figure(figsize=(10,5))
plt.plot(data['Date'], data['Temperature'])
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.savefig("temperature_trend.png")
plt.show()

#  FOR Bar graph: Rainfall vs Date
plt.figure(figsize=(10,5))
plt.bar(data['Date'], data['Rainfall'])
plt.title("Daily Rainfall")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")
plt.savefig("rainfall_chart.png")
plt.show()

# EXPORTING CLEAN DATA
data.to_csv("cleaned_weather.csv", index=False)
print("\nCleaned data saved as cleaned_weather.csv")
