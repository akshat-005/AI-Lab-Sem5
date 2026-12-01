# Alpha-Beta Pruning on a game tree
# Tree nodes: ("MAX" or "MIN", name, [children]) ; leaves: integer utility values
# The children of each node are listed as (name, subtree) so the path can be printed.

INF = float("inf")

TREE = ("MAX", "Root", [
    ("Left", ("MIN", "A", [
        ("Left", ("MAX", "C", [("Left", 10), ("Right", 9)])),
        ("Right", ("MAX", "D", [("Left", 14), ("Right", 18)])),
    ])),
    ("Right", ("MIN", "B", [
        ("Left", ("MAX", "E", [("Left", 5), ("Right", 4)])),
        ("Right", ("MAX", "F (pruned)", [("Left", 50), ("Right", 3)])),
    ])),
])

leaves_visited = []
all_leaves = []

def collect_leaves(node):
    if isinstance(node, int):
        all_leaves.append(node)
        return
    for _, child in node[2]:
        collect_leaves(child)

def max_value(node, alpha, beta, depth):
    if isinstance(node, int):
        leaves_visited.append(node)
        return node
    v = -INF
    for _, child in node[2]:
        v = max(v, min_value(child, alpha, beta, depth + 1))
        if v >= beta:
            print("  " * depth + f"MAX {node[1]}: v = {v} >= beta = {beta}, prune remaining children")
            return v
        alpha = max(alpha, v)
    return v

def min_value(node, alpha, beta, depth):
    if isinstance(node, int):
        leaves_visited.append(node)
        return node
    v = INF
    for _, child in node[2]:
        v = min(v, max_value(child, alpha, beta, depth + 1))
        if v <= alpha:
            print("  " * depth + f"MIN {node[1]}: v = {v} <= alpha = {alpha}, prune remaining children")
            return v
        beta = min(beta, v)
    return v

def exact_value(node):
    if isinstance(node, int):
        return node
    values = [exact_value(child) for _, child in node[2]]
    return max(values) if node[0] == "MAX" else min(values)

def principal_path(node):
    path = []
    while not isinstance(node, int):
        target = exact_value(node)
        for name, child in node[2]:
            if exact_value(child) == target:
                path.append(name)
                node = child
                break
    return path

collect_leaves(TREE)
print("Alpha-beta search from the root (MAX), alpha = -inf, beta = +inf")
value = max_value(TREE, -INF, INF, 0)
path = principal_path(TREE)

evaluated = leaves_visited
pruned = []
remaining = list(evaluated)
for leaf in all_leaves:
    if leaf in remaining:
        remaining.remove(leaf)
    else:
        pruned.append(leaf)

print()
print("Optimal value =", value)
print("Optimal path : Root -> " + " -> ".join(path) + f" (leaf = {value})")
print("Leaf nodes evaluated =", len(evaluated), evaluated)
print("Pruned leaf nodes    =", ", ".join(str(p) for p in pruned))
print("Total leaf nodes     =", len(all_leaves))
print("Leaves pruned        =", len(pruned))
