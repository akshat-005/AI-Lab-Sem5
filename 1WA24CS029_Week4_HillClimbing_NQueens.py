# Hill Climbing (steepest ascent) for the N-Queens problem, N = 4
# state[row] = column of the queen in that row
# cost(state) = number of pairs of queens that attack each other

from itertools import combinations

N = 4

def cost(state):
    return sum(1 for i, j in combinations(range(N), 2)
               if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j))

def neighbours(state):
    for row in range(N):
        for col in range(N):
            if col != state[row]:
                nb = list(state)
                nb[row] = col
                yield tuple(nb)

def print_board(state):
    for row in range(N):
        print("   " + " ".join("Q" if state[row] == col else "." for col in range(N)))

def hill_climbing(start):
    current = tuple(start)
    step = 0
    while True:
        print(f"Step {step}:")
        print("   Current state:", list(current))
        print("   Current cost:", cost(current))
        print_board(current)
        if cost(current) == 0:
            print("Goal reached: no queens attack each other.")
            return current
        best = min(neighbours(current), key=cost)   # first neighbour with the lowest cost
        if cost(best) >= cost(current):
            print("Local minimum reached, no better neighbour.")
            return current
        current = best
        step += 1
        print()

print(f"N-Queens with N = {N}, hill climbing from initial state [0, 0, 0, 0]")
print()
final = hill_climbing([0, 0, 0, 0])
print()
print("Final state:", list(final), " Final cost:", cost(final))
