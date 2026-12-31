# Kaggle Pandas — quick notes

```python
import pandas as pd

# Read and inspect
# df = pd.read_csv("data.csv")
# df.head(); df.info(); df.describe()

# Select and filter
# df["column"]
# df.loc[df["score"] >= 70, ["name", "score"]]
# df.iloc[0:5, 0:3]

# Summarize and group
# df["score"].mean()
# df["category"].value_counts()
# df.groupby("category")["score"].mean()

# Missing values and types
# df.isna().sum()
# df["score"] = pd.to_numeric(df["score"], errors="coerce")
# df["score"] = df["score"].fillna(df["score"].median())

# Combine
# pd.concat([df_a, df_b], ignore_index=True)
# df_a.merge(df_b, on="id", how="left")
```

Before merging, check whether the key is unique and whether the chosen join type matches the question.
