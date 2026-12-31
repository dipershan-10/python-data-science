"""Practice: inspect, clean, summarize, and visualize a small dataset."""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "product": ["A", "B", "A", "C", "B", "A"],
    "price": [10.0, 15.0, None, 20.0, 15.0, 12.0],
    "units": [3, 2, 4, 1, 5, 2],
})
print("Missing values before cleaning:\n", df.isna().sum())
df["price"] = df["price"].fillna(df["price"].median())
df["revenue"] = df["price"] * df["units"]
summary = df.groupby("product", as_index=False)["revenue"].sum()
print(summary)
summary.plot(kind="bar", x="product", y="revenue", legend=False, title="Revenue by product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()
