# Simulated Annealing for the 8-Queens problem
# state[column] = row of the queen in that column
# cost(state) = number of pairs of queens that attack each other

import math
import random
from itertools import combinations

N = 8
T_START = 100.0
COOLING = 0.95
T_MIN = 0.1
SEED = 19   # fixed seed so the run is reproducible

def cost(state):
    return sum(1 for i, j in combinations(range(N), 2)
               if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j))

def print_board(state):
    for row in range(N):
        print("   " + " ".join("Q" if state[col] == row else "." for col in range(N)))

def simulated_annealing():
    current = [random.randrange(N) for _ in range(N)]
    T = T_START
    step = 0
    print("Initial state:", current, " cost =", cost(current))
    while T > T_MIN:
        nxt = list(current)
        col = random.randrange(N)               # one random column ...
        nxt[col] = random.randrange(N)          # ... moved to a random row
        delta_e = cost(current) - cost(nxt)
        if delta_e > 0:
            current = nxt
        else:
            p = math.exp(delta_e / T)
            if random.random() < p:
                current = nxt
        T *= COOLING
        step += 1
        if step % 10 == 0 or cost(current) == 0:
            print(f"Step {step:3d}: T = {T:8.4f}  cost = {cost(current)}")
        if cost(current) == 0:
            break
    return current, step, T

random.seed(SEED)
state, steps, final_T = simulated_annealing()
print()
print("Final state:", state, " cost =", cost(state))
print("Steps:", steps, " final temperature:", round(final_T, 4))
print("Goal reached: no queens attack each other" if cost(state) == 0
      else "Goal not reached")
print_board(state)
