
import matplotlib.pyplot as plt

# Algorithm names
algorithms = [
    "Merge Sort",
    "Knapsack",
    "Dijkstra",
    "Route Planning"
]

# Enter your actual execution times from main.py
times = [
    0.0000288,
    0.0000887,
    0.0000252,
    0.0000967
]

# Create bar graph
plt.bar(algorithms, times)

plt.xlabel("Algorithms")
plt.ylabel("Execution Time (seconds)")
plt.title("Mini-Courier Planner Performance Analysis")

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("performance_graph.png")
plt.show()
