# Data Visualization with Python

**Provider:** IBM / Cognitive Class  
**Course code:** DV0101EN  
**Certificate:** Original certificate PDF and preview image are included in this repository.

## Course overview

This course develops practical Python skills for data science. The notes below summarize the concepts represented by the supplied course outline and provide a study guide for revising them.

## Lessons and learning notes

1. **Introduction to visualization tools and the role of visual communication** — Introduction to visualization tools and the role of visual communication
2. **Basic visualization tools** — line, area, bar, histogram, and box plots
3. **Specialized visualization tools** — scatter plots, bubble charts, and related chart forms
4. **Advanced visualization tools** — dashboards, interactive views, and combining plots
5. **Maps and geospatial data** — map layers, coordinates, and geographic visualizations
6. **Final exam, course feedback, certificate, and badge** — Final exam, course feedback, certificate, and badge

## Core concepts to understand

- Choose a chart based on the question: line charts for trends, bars for category comparisons, histograms for distributions, and scatter plots for relationships.
- Label axes, include units, choose readable scales, and avoid unnecessary decoration.
- A box plot summarizes median, quartiles, and potential outliers.
- Geospatial visualizations place data in geographic context; coordinates and projection choices matter.

### Example

```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [12, 17, 15, 22]
plt.plot(months, sales, marker="o")
plt.title("Monthly sales")
plt.xlabel("Month")
plt.ylabel("Sales (units)")
plt.tight_layout()
plt.show()
```

## Certificate

<details>
<summary>View certificate preview</summary>

![Data Visualization with Python certificate](../../certificates/previews/IBM_Data_Visualization_with_Python_DV0101EN.png)

</details>

- Original PDF: [`IBM_Data_Visualization_with_Python_DV0101EN.pdf`](../../certificates/IBM_Data_Visualization_with_Python_DV0101EN.pdf)
- Online validation: [https://courses.cognitiveclass.ai/certificates/a854323949224260aaec4caa9eca0491](https://courses.cognitiveclass.ai/certificates/a854323949224260aaec4caa9eca0491)

## Practice checklist

- [ ] Reproduce the example in a Python file or notebook.
- [ ] Write notes for each lesson in `notes.md`.
- [ ] Complete the related course activities and record your own results.
- [ ] Add a small independent project demonstrating the skills.

## Completion note

The certificate file is included as supplied. The explanations and examples in this repository are study notes; they are not a copy of the full course lessons or exam questions.
