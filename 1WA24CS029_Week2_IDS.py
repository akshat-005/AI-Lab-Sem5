#8 puzzle using Iterative Deepening Search (IDS)
# Follows the handwritten algorithm: IDS -> Depth-Limited Search with cutoff.
# Moves are tried in the order Down, Left, Up, Right (the blank tile moves).

START = (1, 2, 3,
         5, 0, 6,
         4, 7, 8)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)
MAX_DEPTH = 30
CUTOFF = "cutoff"
FAILURE = "failure"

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

def depth_limited_search(state, path, limit):
    if state == GOAL:
        return path
    if limit == 0:
        return CUTOFF
    cutoff_occurred = False
    for _, child in neighbours(state):
        if child in path:
            continue
        result = depth_limited_search(child, path + [child], limit - 1)
        if result == CUTOFF:
            cutoff_occurred = True
        elif result != FAILURE:
            return result
    return CUTOFF if cutoff_occurred else FAILURE

def ids(start):
    for limit in range(MAX_DEPTH + 1):
        result = depth_limited_search(start, [start], limit)
        if result == CUTOFF:
            print("Depth limit", limit, ": cutoff")
            continue
        if result == FAILURE:
            print("Depth limit", limit, ": failure")
            return None
        print("Depth limit", limit, ": goal found")
        return result
    return None

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()

print("Start state :", START)
print("Goal state  :", GOAL)
print()

path = ids(START)

if path:
    print()
    print("Solution found in", len(path) - 1, "moves")
    for step, state in enumerate(path):
        print("Step", step)
        display(state)
else:
    print("No solution found within depth limit", MAX_DEPTH)
