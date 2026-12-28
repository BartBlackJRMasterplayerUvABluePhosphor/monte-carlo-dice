#tools: random, auto counter and graph
import random
from collections import Counter
import matplotlib.pyplot as plt

simulations = 100_000
counts = Counter()

# Count how often each total occurs.
for _ in range(simulations):
    total = sum(random.randint(1, 6) for _ in range(3))
    counts[total] += 1

totals = list(range(3, 19))
estimated = [counts[total] / simulations for total in totals]

# Count all 216 possible ordered outcomes for comparison.
exact_counts = Counter(
    a + b + c
    for a in range(1, 7)
    for b in range(1, 7)
    for c in range(1, 7)
)
exact = [exact_counts[total] / 216 for total in totals]

for total, probability in zip(totals, estimated):
    print(f"Total {total:2}: {probability:.2%}")

# Bars show the simulation; dots show the exact probabilities.
plt.bar(totals, [p * 100 for p in estimated],
        label="Monte Carlo estimate", color="steelblue")
plt.plot(totals, [p * 100 for p in exact],
         "o--", color="darkorange", label="Exact probability")

plt.title(f"Sum of three fair dice — {simulations:,} trials")
plt.xlabel("Total of three dice")
plt.ylabel("Probability (%)")
plt.xticks(totals)
plt.legend()
plt.tight_layout()
plt.savefig("dice_distribution.png", dpi=150)
plt.show()
