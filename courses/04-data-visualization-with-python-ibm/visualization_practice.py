"""Practice: create a few common data visualizations."""
import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D"]
counts = [12, 19, 7, 15]

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
axes[0].bar(categories, counts)
axes[0].set(title="Category counts", xlabel="Category", ylabel="Count")
axes[1].hist(counts, bins=4, edgecolor="black")
axes[1].set(title="Distribution of counts", xlabel="Count", ylabel="Frequency")
fig.tight_layout()
plt.show()
