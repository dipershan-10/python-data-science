import pandas as pd

data = {
    "name": ["Asha", "Ben", "Chen"],
    "score": [88, 92, 79],
    "passed": [True, True, True],
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)
print("\nSummary:")
print(df.describe(numeric_only=True))
print("\nRows with score >= 85:")
print(df.loc[df["score"] >= 85])
