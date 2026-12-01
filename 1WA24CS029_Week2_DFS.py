#8 puzzle using Depth First Search (DFS), depth limited
# Follows the handwritten algorithm: DFS(state, path, limit)
# Moves are tried in the order Down, Left, Up, Right (the blank tile moves).

START = (1, 2, 3,
         0, 4, 6,
         7, 5, 8)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)
LIMIT = 12

MOVES = [("Down", 1, 0), ("Left", 0, -1), ("Up", -1, 0), ("Right", 0, 1)]

def neighbours(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for name, dr, dc in MOVES:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new_state = list(state)
            target = r * 3 + c
            new_state[blank], new_state[target] = new_state[target], new_state[blank]
            yield name, tuple(new_state)

def dfs(state, path, limit):
    if state == GOAL:
        return path
    if len(path) - 1 == limit:
        return None
    for name, child in neighbours(state):
        if child not in path:
            result = dfs(child, path + [child], limit)
            if result is not None:
                return result
    return None

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()

print("Start state :", START)
print("Goal state  :", GOAL)
print("Depth limit :", LIMIT)
print()

path = dfs(START, [START], LIMIT)

if path:
    print("Solution found in", len(path) - 1, "moves")
    for step, state in enumerate(path):
        print("Step", step)
        display(state)
else:
    print("No solution found within depth limit", LIMIT)
