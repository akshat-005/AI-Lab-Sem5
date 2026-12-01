# First-Order Logic: Resolution refutation (set-of-support strategy)
# Problem 1 (FOL):  Mother(Leela, Oshin), Alive(Leela),
#                   Mother(x, y) -> Parent(x, y),
#                   (Parent(x, y) & Alive(x)) -> Older(x, y)
#                   Prove: Older(Leela, Oshin)
# Problem 2 (propositional): Humidity v Cloudy, Cloudy -> Rain, Humidity -> Hot, ~Hot
#                   Prove: Rain
# Literal = (negated, predicate, args). Variables are lowercase. Propositional atoms have args ().

from itertools import count

LEELA_KB = [
    [(False, "Mother", ("Leela", "Oshin"))],
    [(False, "Alive", ("Leela",))],
    [(True, "Mother", ("x", "y")), (False, "Parent", ("x", "y"))],
    [(True, "Parent", ("x", "y")), (True, "Alive", ("x",)), (False, "Older", ("x", "y"))],
]
LEELA_QUERY = (False, "Older", ("Leela", "Oshin"))

HUMIDITY_KB = [
    [(False, "Humidity", ()), (False, "Cloudy", ())],
    [(True, "Cloudy", ()), (False, "Rain", ())],
    [(True, "Humidity", ()), (False, "Hot", ())],
    [(True, "Hot", ())],
]
HUMIDITY_QUERY = (False, "Rain", ())

def is_var(t):
    return t[:1].islower()

def resolve_term(t, theta):
    while is_var(t) and t in theta:
        t = theta[t]
    return t

def unify_flat(a, b, theta):
    a, b = resolve_term(a, theta), resolve_term(b, theta)
    if a == b:
        return theta
    if is_var(a):
        return {**theta, a: b}
    if is_var(b):
        return {**theta, b: a}
    return None

def literal_str(lit):
    neg, pred, args = lit
    body = f"{pred}({', '.join(args)})" if args else pred
    return ("~" if neg else "") + body

def clause_str(clause):
    if not clause:
        return "{}  (empty clause)"
    return "{" + ", ".join(sorted(literal_str(l) for l in clause)) + "}"

def rename(clause, tag):
    return frozenset((neg, pred, tuple(a + tag if is_var(a) else a for a in args))
                     for neg, pred, args in clause)

def resolve_pair(c1, c2, tag):
    c2 = rename(c2, tag)
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1[2]) == len(l2[2]):
                theta = {}
                for a, b in zip(l1[2], l2[2]):
                    theta = unify_flat(a, b, theta)
                    if theta is None:
                        break
                if theta is None:
                    continue
                rest = (c1 - {l1}) | (c2 - {l2})
                resolvent = frozenset(
                    (neg, pred, tuple(resolve_term(a, theta) for a in args))
                    for neg, pred, args in rest)
                return resolvent, l1, l2
    return None

def resolution(kb_clauses, query, max_steps=5000):
    # Set-of-support: every resolution uses the negated query or one of its resolvents.
    usable = [frozenset(c) for c in kb_clauses]
    negated_query = frozenset([(not query[0], query[1], query[2])])
    labels = {}
    for c in usable:
        labels[c] = f"C{len(labels) + 1}"
    labels[negated_query] = f"C{len(labels) + 1}"
    print("Clauses (knowledge base plus negated query):")
    for c, name in labels.items():
        print(f"  {name}: {clause_str(c)}")
    print()
    sos = [negated_query]
    processed = []
    seen = set(labels)
    steps = 0
    tag_no = count(1)
    while sos:
        given = sos.pop(0)
        processed.append(given)
        for other in usable + processed:
            if other is given:
                continue
            result = resolve_pair(given, other, f"_{next(tag_no)}")
            if not result:
                continue
            resolvent, l1, l2 = result
            if not resolvent:
                steps += 1
                print(f"Step {steps}: resolve {labels[given]} and {labels[other]} on "
                      f"{literal_str(l1)} / {literal_str(l2)}")
                print("   -> {}  (empty clause)")
                return True, steps
            if resolvent in seen or steps >= max_steps:
                continue
            seen.add(resolvent)
            labels[resolvent] = f"C{len(labels) + 1}"
            sos.append(resolvent)
            steps += 1
            print(f"Step {steps}: resolve {labels[given]} and {labels[other]} on "
                  f"{literal_str(l1)} / {literal_str(l2)}")
            print(f"   -> {labels[resolvent]} = {clause_str(resolvent)}")
    return False, steps

def prove(title, kb, query):
    print(title)
    print()
    proved, steps = resolution(kb, query)
    print()
    name = literal_str((False, query[1], query[2]))
    if proved:
        print(f"RESULT: {name} is PROVED (empty clause derived in {steps} resolution steps).")
    else:
        print(f"RESULT: {name} could NOT be proved.")
    print()

prove("PROBLEM 1 (first-order logic): prove Older(Leela, Oshin)", LEELA_KB, LEELA_QUERY)
prove("PROBLEM 2 (propositional logic): prove Rain", HUMIDITY_KB, HUMIDITY_QUERY)
