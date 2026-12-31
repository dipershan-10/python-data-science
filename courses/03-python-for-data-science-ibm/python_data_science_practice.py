"""Practice: Python data structures and NumPy basics."""
import numpy as np

student = {"name": "Asha", "scores": [78, 85, 92]}
average = sum(student["scores"]) / len(student["scores"])
print(f"{student['name']}'s average: {average:.1f}")

scores_array = np.array(student["scores"])
print("NumPy mean:", scores_array.mean())
print("Scores + 5:", scores_array + 5)
