import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("CardMasterListSeason18_12082020.csv")

counts = df["team.card1.name"].value_counts()

plt.figure()
plt.bar(counts.index, counts.values)
plt.xlabel("Card Name")
plt.ylabel("Count")
plt.title("Card Frequency (Bar Chart)")
plt.xticks(rotation=90, size=6)
plt.tight_layout()
plt.show()

top5 = counts.head(5)
plt.figure()
plt.pie(top5.values, labels=top5.index, autopct="%1.1f%%")
plt.title("Top 5 Most Used Cards")
plt.show()
