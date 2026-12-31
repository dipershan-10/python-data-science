# NumPy, Pandas, Matplotlib — quick notes

## NumPy
- `np.array(...)` creates an ndarray.
- `.shape`, `.ndim`, and `.dtype` describe an array.
- Use vectorized operations instead of Python loops when appropriate.
- Boolean masks select values meeting a condition.

## Pandas
- `pd.read_csv(...)` loads tabular data.
- `df.head()`, `df.info()`, and `df.describe()` are useful first inspections.
- `df.loc[...]` selects by labels; `df.iloc[...]` selects by integer position.
- `isna()`, `fillna()`, and `dropna()` help inspect and handle missing values.
- `groupby()` performs split-apply-combine summaries.

## Visualization
- Histogram: distribution of one numeric variable.
- Box plot: median, quartiles, and potential outliers.
- Scatter plot: relationship between two numeric variables.
- Always add a title, axis labels, and units where applicable.
