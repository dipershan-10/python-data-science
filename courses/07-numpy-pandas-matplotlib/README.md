# 7. NumPy, Pandas, Matplotlib

**Level:** Beginner  \
**Estimated duration:** 8 hours  \
**Updated in supplied course outline:** December 20, 2026  \
**Certificate:** No certificate file was supplied.

## Course overview

This course outline focuses on the core Python data stack: managing environments, working in notebooks, manipulating numerical arrays with NumPy, analyzing tabular data with Pandas, and communicating results with Matplotlib and Seaborn.

## Skills listed

Pandas, NumPy, Jupyter Notebooks, Python package management, Anaconda, Matplotlib, Python packaging, and Pip.

## Prerequisites listed

- Basic Python
- Python Certified Entry-Level Programmer
- Professional written and spoken English

## Six lessons and what to learn

### 1. Anaconda
Anaconda helps manage Python environments and packages used in data science. Environments isolate project dependencies so different projects can use different package versions.

```bash
conda create -n data-skills python=3.11
conda activate data-skills
conda install numpy pandas matplotlib seaborn jupyter
```

### 2. Jupyter Notebooks
Notebooks combine executable code, output, visualizations, and explanatory Markdown. They are useful for exploration and communicating analysis. Keep production workflows reproducible and move stable logic into tested Python modules when appropriate.

```bash
jupyter notebook
```

### 3. NumPy
NumPy provides fast, multidimensional arrays and vectorized operations. Learn array creation, shape, indexing, slicing, broadcasting, aggregation, and boolean filtering.

```python
import numpy as np
values = np.array([2, 4, 6, 8])
print(values.mean(), values * 3, values[values > 4])
```

### 4. Pandas
Pandas provides Series (one-dimensional labeled data) and DataFrames (two-dimensional labeled tables). Learn to read CSV files, inspect rows and columns, select/filter data, handle missing values, group records, and combine tables.

```python
import pandas as pd
df = pd.DataFrame({"team": ["A", "A", "B"], "points": [4, 7, 5]})
print(df.groupby("team")["points"].mean())
```

### 5. Matplotlib and Seaborn Part 1
Use histograms, box plots, and distribution plots to understand one variable. Inspect skew, spread, and outliers; do not hide important data points without justification.

### 6. Matplotlib and Seaborn Part 2
Use scatter plots and related charts to explore relationships between two variables. Remember that correlation does not establish causation.

## Instructors listed in the supplied outline

- Mat Leonard — Senior Data Engineer, Octave
- Juan Delgado — Computational Physicist
- Juno Lee — Curriculum Lead at Udacity
- Mike Yi, PhD — Data Scientist, AMD

## Practice checklist

- [ ] Create an isolated environment and install the listed packages.
- [ ] Create a notebook with Markdown explanations and executable cells.
- [ ] Build NumPy arrays and calculate summary statistics.
- [ ] Load a CSV with Pandas and handle missing values.
- [ ] Create a histogram and box plot.
- [ ] Create a scatter plot and describe the relationship without claiming causation.

## Practice files

- [NumPy basics](../../examples/numpy_basics.py)
- [Pandas basics](../../examples/pandas_basics.py)
- [Matplotlib basics](../../examples/matplotlib_basics.py)
