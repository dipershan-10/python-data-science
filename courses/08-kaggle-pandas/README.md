# 8. Pandas — Kaggle Learn

**Platform:** Kaggle Learn  \
**Instructor shown in supplied outline:** Aleksey Bilogur  \
**Estimated time:** 4 hours  \
**Cost:** Free  \
**Certificate:** No certificate image or PDF was supplied.

**Course:** [Kaggle Learn — Pandas](https://www.kaggle.com/learn/pandas)  
**Builds on:** [Kaggle Python](https://www.kaggle.com/learn/python)

## Course overview

This hands-on course develops practical Pandas data manipulation skills through six lessons and associated coding exercises. The key workflow is to load data, inspect it, select the relevant rows and columns, calculate summaries, group records, handle data-quality issues, and combine sources.

## Lessons

### 1. Creating, Reading and Writing
Learn to create Series and DataFrames by hand and load data from files. Understand CSV reading, row/column labels, and exporting results.

Tutorial: [Creating, Reading and Writing](https://www.kaggle.com/code/residentmario/creating-reading-and-writing)  
Exercise: [Open exercise](https://www.kaggle.com/code/fork/587970)

### 2. Indexing, Selecting & Assigning
Select columns, rows, and subsets using column names, `loc`, `iloc`, and boolean conditions. Create or update columns without unintentionally modifying unrelated data.

Tutorial: [Indexing, Selecting & Assigning](https://www.kaggle.com/code/residentmario/indexing-selecting-assigning)

### 3. Summary Functions and Maps
Use methods such as `describe`, `mean`, `value_counts`, and `map` to extract insights and transform values.

Tutorial: [Summary Functions and Maps](https://www.kaggle.com/code/residentmario/summary-functions-and-maps)  
Exercise: [Open exercise](https://www.kaggle.com/code/fork/595524)

### 4. Grouping and Sorting
Use `groupby` to summarize categories and `sort_values` to rank results. Understand aggregation and multi-column grouping.

Tutorial: [Grouping and Sorting](https://www.kaggle.com/code/residentmario/grouping-and-sorting)

### 5. Data Types and Missing Values
Inspect dtypes, convert columns, identify missing values, and decide whether to fill or remove missing records based on the analysis question.

Tutorial: [Data Types and Missing Values](https://www.kaggle.com/code/residentmario/data-types-and-missing-values)

### 6. Renaming and Combining
Rename columns and indexes for clarity. Combine DataFrames with `concat`, `join`, and `merge` while checking keys and row counts.

Tutorial: [Renaming and Combining](https://www.kaggle.com/code/residentmario/renaming-and-combining)  
Exercise: [Open exercise](https://www.kaggle.com/code/fork/638064)

## Example workflow

```python
import pandas as pd

sales = pd.DataFrame({
    "region": ["East", "West", "East", "North"],
    "sales": [120, 90, 150, 110],
})
print(sales.head())
print(sales["sales"].describe())
print(sales.groupby("region")["sales"].sum().sort_values(ascending=False))
```

## Learning outcomes

After working through the six lessons, you should be able to load tabular data, select and assign values, summarize columns, map transformations, group and sort records, inspect and handle missing data, rename labels, and combine DataFrames.

## Practice checklist

- [ ] Load a CSV into a DataFrame.
- [ ] Select a column and filter rows with a condition.
- [ ] Add a calculated column.
- [ ] Calculate summary statistics and value counts.
- [ ] Group by a category and sort the result.
- [ ] Check missing values and data types.
- [ ] Merge two small DataFrames and verify the result.

## Further learning

- [Geospatial Analysis](https://www.kaggle.com/learn/geospatial-analysis)
- [Data Cleaning](https://www.kaggle.com/learn/data-cleaning)
- [Intermediate Machine Learning](https://www.kaggle.com/learn/intermediate-machine-learning)
