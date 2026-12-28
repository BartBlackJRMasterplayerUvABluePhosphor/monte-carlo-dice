# Monte Carlo Dice Simulation

My first Python probability project, built while learning GitHub.

## What it does

- Simulates 100,000 rolls of three fair six-sided dice.
- Estimates the probability of every total from 3 to 18.
- Compares the estimates with exact probabilities.
- Displays a graph and saves it as dice_distribution.png.

## How to run

Requires Python and Matplotlib.

Install the graphing library:

```sh
python -m pip install matplotlib
```

Run the program:

```sh
python monte_carlo.py
```

## Understanding the graph

Blue bars show simulated probabilities.
Orange dots show exact probabilities calculated from all
216 possible ordered dice outcomes.

Totals 10 and 11 are the most likely, each with a probability
of 12.5%. Results vary slightly each run because the simulation
uses random rolls.

## Example result

![Simulated and exact probabilities for three dice](dice_distribution.png)
