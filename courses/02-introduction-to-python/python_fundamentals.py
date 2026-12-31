"""Small practice examples for Introduction to Python Programming."""

# Data types and operators
name = "Dipershan"
completed_lessons = 6
progress = completed_lessons / 9
print(f"{name}: {progress:.0%} of lessons")

# Data structures
scores = [82, 91, 76, 88]
profile = {"name": name, "scores": scores}
print("Average score:", sum(profile["scores"]) / len(profile["scores"]))

# Control flow
for score in scores:
    label = "pass" if score >= 50 else "review"
    print(score, label)

# Functions
def celsius_to_fahrenheit(celsius: float) -> float:
    return (celsius * 9 / 5) + 32

print("25°C in Fahrenheit:", celsius_to_fahrenheit(25))
