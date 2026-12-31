# Python for Data Science

**Provider:** IBM / Cognitive Class  
**Course code:** PY0101EN  
**Certificate:** Original certificate PDF and preview image are included in this repository.

## Course overview

This course develops practical Python skills for data science. The notes below summarize the concepts represented by the supplied course outline and provide a study guide for revising them.

## Lessons and learning notes

1. **Welcome and course orientation** — Welcome and course orientation
2. **Python basics** — expressions, variables, types, strings, and operations
3. **Python data structures** — tuples, lists, sets, and dictionaries
4. **Programming fundamentals** — conditions, loops, functions, objects, and classes
5. **Working with data in Python** — reading and writing files and working with common data formats
6. **NumPy arrays and simple APIs** — array operations and introductory API requests
7. **Course summary and exam preparation** — Course summary and exam preparation

## Core concepts to understand

- Python variables refer to values; use appropriate types and convert data explicitly when needed.
- Lists are mutable sequences; tuples are immutable sequences; sets store unique elements; dictionaries map keys to values.
- Branches and loops express program logic. Functions help reuse code and classes group data with behavior.
- File handling should use context managers such as `with open(...)`.
- NumPy arrays support efficient vectorized numerical operations.
- APIs allow programs to request structured data from external services; protect credentials and respect API terms.

### Example

```python
import numpy as np

values = np.array([12, 15, 18, 21])
print("Mean:", values.mean())
print("Scaled:", values * 2)
```

## Certificate

<details>
<summary>View certificate preview</summary>

![Python for Data Science certificate](../../certificates/previews/IBM_Python_101_for_Data_Science_PY0101EN.png)

</details>

- Original PDF: [`IBM_Python_101_for_Data_Science_PY0101EN.pdf`](../../certificates/IBM_Python_101_for_Data_Science_PY0101EN.pdf)
- Online validation: [https://courses.cognitiveclass.ai/certificates/6ef6914723e44b1d9e3c9c34dcb5afce](https://courses.cognitiveclass.ai/certificates/6ef6914723e44b1d9e3c9c34dcb5afce)

## Practice checklist

- [ ] Reproduce the example in a Python file or notebook.
- [ ] Write notes for each lesson in `notes.md`.
- [ ] Complete the related course activities and record your own results.
- [ ] Add a small independent project demonstrating the skills.

## Completion note

The certificate file is included as supplied. The explanations and examples in this repository are study notes; they are not a copy of the full course lessons or exam questions.
