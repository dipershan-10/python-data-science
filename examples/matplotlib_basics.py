import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
values = [12, 18, 15, 24, 29]

plt.plot(months, values, marker="o")
plt.title("Example Monthly Values")
plt.xlabel("Month")
plt.ylabel("Value")
plt.grid(True)
plt.tight_layout()
plt.show()
