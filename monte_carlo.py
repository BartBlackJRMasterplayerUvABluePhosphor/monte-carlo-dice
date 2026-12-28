import random

# Simulate 100,000 rolls of three fair dice.
simulations = 100_000
successes = 0

for _ in range(simulations):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    die3 = random.randint(1, 6)

 # Count rolls whose total is exactly 11.
    if die1 + die2 + die3 == 11:
        successes += 1

  probability = successes / simulations
print(f"Rolls simulated: {simulations:,}")
print(f"Rolls totaling 11: {successes:,}")
print(f"Estimated probability: {probability:.2%}")
print("Exact probability: 12.50%")
