import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
order = ["Good", "Satisfactory", "Poor", "Very Poor", "Severe"]
df["AQI_Category"] = pd.Categorical(df["AQI_Category"], categories=order, ordered=True)

counts = df["AQI_Category"].value_counts().sort_index()
sns.barplot(x=counts.index, y=counts.values, hue=counts.index,
            palette="Reds", dodge=False, legend=False)
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")
plt.title("Readings by AQI Category")
plt.tight_layout()
plt.show()

print(df[["City", "Station", "Month", "AQI_Category"]].sort_values("AQI_Category").to_string(index=False))
