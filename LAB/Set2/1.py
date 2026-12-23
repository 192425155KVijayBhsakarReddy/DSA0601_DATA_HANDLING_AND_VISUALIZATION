import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
df_long = pd.melt(df, id_vars=["Station"], value_vars=["PM2_5", "PM10", "NO2"],
                  var_name="Pollutant", value_name="Level")

sns.barplot(x="Station", y="Level", hue="Pollutant",
            palette=["#1f77b4", "#ff7f0e", "#2ca02c"], data=df_long)
plt.axhline(60, color="red", linestyle="--", label="60 µg/m³ limit")
plt.xticks(rotation=25)
plt.ylabel("Concentration (µg/m³)")
plt.title("Pollutant Levels by Station")
plt.legend()
plt.tight_layout()
plt.show()

print("Stations exceeding 60 µg/m³:")
print(df_long[df_long["Level"] > 60].to_string(index=False))
