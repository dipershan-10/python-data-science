# 2. Introduction to Python Programming

**Provider:** Udacity  
**Course resource:** [Udacity course enrollment](https://udacity.com/enrollment/ud1110)  
**Further learning:** [Intermediate Python Nanodegree](https://www.udacity.com/course/intermediate-python-nanodegree--nd303)  
**Certificate:** No certificate file was supplied for this course.

## Course overview

Python is a readable, general-purpose programming language used for automation, web development, scientific computing, data analysis, and machine learning. This course outline progresses from basic syntax to reusable functions, scripts, and advanced language features.

## Lessons and learning notes

### 1. Why Python programming?
Python has a clear syntax, a large standard library, and a broad package ecosystem. It is commonly used for scripting, data work, APIs, and application development.

```python
print("Hello, Python!")
name = "Dipershan"
print(f"Welcome, {name}!")
```

### 2. Explore more
Use the Python documentation, interactive interpreter, and small experiments to learn unfamiliar features. Read error messages from the bottom up and reduce bugs to a small reproducible example.

### 3. Data types and operators
Core types include `int`, `float`, `str`, `bool`, and `None`. Operators perform arithmetic, comparisons, boolean logic, and assignment.

```python
age = 20
height = 1.72
is_student = True
message = "Python"
print(age + 2, height * 100, message.lower())
print(age >= 18 and is_student)
```

### 4. Data structures
- **List:** ordered and mutable, e.g. `[2, 4, 6]`.
- **Tuple:** ordered and immutable, e.g. `(10, 20)`.
- **Dictionary:** key/value mapping, e.g. `{"name": "Asha"}`.
- **Set:** collection of unique values, e.g. `{1, 2, 3}`.

```python
scores = [78, 91, 85]
student = {"name": "Asha", "score": 91}
unique_scores = set(scores)
print(student["name"], sum(scores) / len(scores), unique_scores)
```

### 5. Control flow
Use `if`/`elif`/`else` for decisions and `for`/`while` for repetition. `break` exits a loop; `continue` skips to the next iteration.

```python
for score in [45, 72, 88]:
    if score >= 80:
        result = "Excellent"
    elif score >= 50:
        result = "Pass"
    else:
        result = "Try again"
    print(score, result)
```

### 6. Functions
Functions package reusable behavior. Parameters are inputs; `return` sends a result to the caller. Use descriptive names and keep each function focused.

```python
def average(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)

print(average([70, 80, 90]))
```

### 7. Scripting
A script is a `.py` file executed by Python. Use a main guard to keep code importable:

```python
def main():
    print("Running my Python script")

if __name__ == "__main__":
    main()
```

Run it with `python filename.py`.

### 8. Advanced topics
Further Python study commonly includes comprehensions, exceptions, modules, file handling, iterators, generators, decorators, and object-oriented programming. Learn each feature by writing small examples and tests.

### 9. What's next?
Build small projects, read documentation, use version control, and practice debugging. The intermediate program introduces object-oriented programming, decorators, generators, APIs, web frameworks, and third-party libraries.

## Practice checklist

- [ ] Write a program that converts Celsius to Fahrenheit.
- [ ] Store and summarize a list of test scores.
- [ ] Use a dictionary to represent a student record.
- [ ] Write a function that returns the largest number in a list.
- [ ] Read a text file and count its words.
- [ ] Split a program into a reusable module and a main script.

Starter file: [`python_fundamentals.py`](python_fundamentals.py).
