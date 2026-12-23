import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")

# Cost per kWh for each session
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]
print(df[["Session_ID", "Station_City", "Cost_per_kWh"]])

# Average cost per kWh by city (sorted highest to lowest)
avg = df.groupby("Station_City")["Cost_per_kWh"].mean().sort_values(ascending=True)
print("\nAverage Cost per kWh (highest to lowest):")
print(avg[::-1])

# Cleveland dot plot (highest city at top)
plt.hlines(y=avg.index, xmin=14, xmax=avg.values, color="grey", linestyle="--")
plt.plot(avg.values, avg.index, "o", markersize=10, color="red")
plt.xlim(14, 16.5)
plt.xlabel("Average Cost per kWh (Rs)")
plt.ylabel("Station City")
plt.title("Average Cost per kWh by City")
plt.show()
