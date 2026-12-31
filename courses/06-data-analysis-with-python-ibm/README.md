# Data Analysis with Python

**Provider:** IBM / Cognitive Class  
**Course code:** DA0101EN  
**Certificate:** Original certificate PDF and preview image are included in this repository.

## Course overview

This course develops practical Python skills for data science. The notes below summarize the concepts represented by the supplied course outline and provide a study guide for revising them.

## Lessons and learning notes

1. **Introduction to the data analysis workflow and Python tools** — Introduction to the data analysis workflow and Python tools
2. **Data wrangling** — handle missing values, correct formats, normalize, and bin data
3. **Exploratory data analysis** — descriptive statistics, visualization, and relationships
4. **Model development** — features, regression, and fitting models to data
5. **Model evaluation** — train/test split, metrics, and checking generalization
6. **Exam, course feedback, certificate, and badge** — Exam, course feedback, certificate, and badge

## Core concepts to understand

- Start by understanding the question, dataset, rows, columns, units, and data types.
- Data wrangling includes fixing data types, handling missing values, removing duplicates, and standardizing inconsistent values.
- Exploratory analysis uses summary statistics and charts to understand distributions, outliers, and relationships.
- Model development includes selecting a target, preparing features, choosing an algorithm, and fitting it.
- Evaluate with held-out data and appropriate metrics; a good training score alone does not prove generalization.

### Example: inspect and clean a small dataset

```python
import pandas as pd

df = pd.DataFrame({"age": [21, 32, None, 28], "city": ["A", "B", "A", None]})
print(df.info())
print(df.isna().sum())
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna("Unknown")
print(df.describe(include="all"))
```

## Certificate

<details>
<summary>View certificate preview</summary>

![Data Analysis with Python certificate](../../certificates/previews/IBM_Data_Analysis_with_Python_DA0101EN.png)

</details>

- Original PDF: [`IBM_Data_Analysis_with_Python_DA0101EN.pdf`](../../certificates/IBM_Data_Analysis_with_Python_DA0101EN.pdf)
- Online validation: [https://courses.cognitiveclass.ai/certificates/690dac14678a43e3b0646c087bc17f6c](https://courses.cognitiveclass.ai/certificates/690dac14678a43e3b0646c087bc17f6c)

## Practice checklist

- [ ] Reproduce the example in a Python file or notebook.
- [ ] Write notes for each lesson in `notes.md`.
- [ ] Complete the related course activities and record your own results.
- [ ] Add a small independent project demonstrating the skills.

## Completion note

The certificate file is included as supplied. The explanations and examples in this repository are study notes; they are not a copy of the full course lessons or exam questions.
