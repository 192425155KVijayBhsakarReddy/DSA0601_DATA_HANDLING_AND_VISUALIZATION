import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")

sns.violinplot(x="Charger_Type", y="Duration_min", hue="Charger_Type",
               palette=["mediumpurple", "gold"], legend=False, data=df)
sns.stripplot(x="Charger_Type", y="Duration_min", data=df, color="black", jitter=True)

plt.xlabel("Charger Type")
plt.ylabel("Duration (min)")
plt.title("Duration by Charger Type")
plt.show()

print(df.groupby("Charger_Type")["Duration_min"].describe())
