import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
data = df.set_index("Station")[["PM2_5", "PM10", "NO2"]]

sns.heatmap(data, annot=True, fmt="d", cmap="viridis")
plt.title("Pollutant Levels Heatmap (Station × Pollutant)")
plt.tight_layout()
plt.show()
