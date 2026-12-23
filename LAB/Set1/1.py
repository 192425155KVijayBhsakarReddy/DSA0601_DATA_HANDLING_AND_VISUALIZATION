import pandas as pd, numpy as np, matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")
theta = df["Start_Hour"] * np.pi / 12

fig, ax1 = plt.subplots(figsize=(10, 4), subplot_kw={'projection': 'polar'})
ax1.set_position([0.05, 0.15, 0.4, 0.7])
ax1.bar(theta, df["Energy_kWh"], width=0.25, color="teal")
ax1.set(theta_zero_location='N', theta_direction=-1,
        xticks=np.linspace(0, 2 * np.pi, 24, endpoint=False),
        xticklabels=range(24), title="Radial")

ax2 = fig.add_subplot(122)
ax2.bar(df["Start_Hour"], df["Energy_kWh"], color="coral")
ax2.set(xlabel="Start Hour", ylabel="Energy (kWh)", title="Cartesian")

plt.show()
