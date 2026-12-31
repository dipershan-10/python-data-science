# Machine Learning with Python

**Provider:** IBM / Cognitive Class  
**Course code:** ML0101EN  
**Certificate:** Original certificate PDF and preview image are included in this repository.

## Course overview

This course develops practical Python skills for data science. The notes below summarize the concepts represented by the supplied course outline and provide a study guide for revising them.

## Lessons and learning notes

1. **Machine learning overview** — supervised and unsupervised learning
2. **Regression** — predict continuous values and evaluate prediction errors
3. **Classification** — predict categories and assess model performance
4. **Clustering** — group similar observations without target labels
5. **Recommender systems** — estimate user-item relevance and suggest items
6. **Final exam, course feedback, certificate, and badge** — Final exam, course feedback, certificate, and badge

## Core concepts to understand

- **Supervised learning** learns from labeled examples; regression predicts numbers and classification predicts categories.
- **Unsupervised learning** finds structure in unlabeled data; clustering is a common example.
- Split data into training and test sets to estimate performance on unseen examples.
- Scale features when the algorithm is sensitive to feature magnitude. Fit preprocessing only on training data to avoid leakage.
- Regression metrics include MAE, MSE, RMSE, and R². Classification metrics include accuracy, precision, recall, F1, and confusion matrix.
- Recommender systems estimate which items may be relevant to a user using content, user behavior, or both.

### Example: a basic regression workflow

```python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

data = load_diabetes()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)
model = LinearRegression().fit(X_train, y_train)
predictions = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, predictions))
```

## Certificate

<details>
<summary>View certificate preview</summary>

![Machine Learning with Python certificate](../../certificates/previews/IBM_Machine_Learning_with_Python_ML0101EN.png)

</details>

- Original PDF: [`IBM_Machine_Learning_with_Python_ML0101EN.pdf`](../../certificates/IBM_Machine_Learning_with_Python_ML0101EN.pdf)
- Online validation: [https://courses.cognitiveclass.ai/certificates/5c0658681f2f460c88848cd4e070fb12](https://courses.cognitiveclass.ai/certificates/5c0658681f2f460c88848cd4e070fb12)

## Practice checklist

- [ ] Reproduce the example in a Python file or notebook.
- [ ] Write notes for each lesson in `notes.md`.
- [ ] Complete the related course activities and record your own results.
- [ ] Add a small independent project demonstrating the skills.

## Completion note

The certificate file is included as supplied. The explanations and examples in this repository are study notes; they are not a copy of the full course lessons or exam questions.
