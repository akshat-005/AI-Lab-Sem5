# First-Order Logic: Forward Chaining (FOL-FC-ASK)
# Knowledge base: Animal / Tommy example. Variables are lowercase (x).
# Each rule is (premises, conclusion); facts are ground atoms.

FAILURE = None

RULES = [
    ([("Mammal", "x"), ("Sharp-teeth", "x")], ("Carnivore", "x")),   # R1
    ([("Dog", "x")], ("Mammal", "x")),                               # R2
    ([("Barks", "x"), ("Four-legs", "x")], ("Dog", "x")),            # R3
    ([("Feathers", "x"), ("Lay-eggs", "x")], ("Bird", "x")),         # R4
    ([("Bird", "x")], ("Fly", "x")),                                 # R5
]

FACTS = {
    ("Barks", "Tommy"),        # R6
    ("Four-legs", "Tommy"),    # R7
    ("Sharp-teeth", "Tommy"),  # R8
}

QUERY = ("Carnivore", "Tommy")

def is_variable(t):
    return isinstance(t, str) and t[:1].islower()

def resolve(t, theta):
    while is_variable(t) and t in theta:
        t = theta[t]
    return t

def unify_atom(a, b, theta):
    # Atoms here have the form (predicate, argument); no nested functions.
    if a[0] != b[0] or len(a) != len(b):
        return FAILURE
    theta = dict(theta)
    for x, y in zip(a[1:], b[1:]):
        x, y = resolve(x, theta), resolve(y, theta)
        if x == y:
            continue
        if is_variable(x):
            theta[x] = y
        elif is_variable(y):
            theta[y] = x
        else:
            return FAILURE
    return theta

def substitute_atom(atom, theta):
    return (atom[0], *[resolve(a, theta) for a in atom[1:]])

def find_substitutions(premises, facts, theta):
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for fact in facts:
        new_theta = unify_atom(first, fact, theta)
        if new_theta is not FAILURE:
            yield from find_substitutions(rest, facts, new_theta)

def fol_fc_ask(facts, rules, query):
    facts = set(facts)
    iteration = 0
    while True:
        iteration += 1
        new_facts = set()
        for rule_no, (premises, conclusion) in enumerate(rules, 1):
            for theta in find_substitutions(premises, facts, {}):
                inferred = substitute_atom(conclusion, theta)
                if inferred not in facts and inferred not in new_facts:
                    new_facts.add(inferred)
                    print(f"Iteration {iteration}: rule R{rule_no} infers {show(inferred)}")
        if not new_facts:
            print(f"Iteration {iteration}: no new facts")
            return False
        facts |= new_facts
        for fact in facts:
            if unify_atom(query, fact, {}) is not FAILURE:
                return True

def show(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"

print("Facts :", ", ".join(sorted(show(f) for f in FACTS)))
print("Query :", show(QUERY))
print()
proved = fol_fc_ask(FACTS, RULES, QUERY)
print()
if proved:
    print(f"Query {show(QUERY)} is PROVED by forward chaining.")
else:
    print(f"Query {show(QUERY)} cannot be proved.")
