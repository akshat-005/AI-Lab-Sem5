# Propositional Logic
# Part 1: truth-table classification of formulas (Valid / Unsatisfiable / Neither)
# Part 2: TT-Entails(KB, alpha): does the knowledge base entail the query?
# Connectives: ~ (not), & (and), v (or), -> (implies), <-> (if and only if)

from itertools import product

def implies(a, b):
    return (not a) or b

def iff(a, b):
    return a == b

def models(symbols):
    for values in product([True, False], repeat=len(symbols)):
        yield dict(zip(symbols, values))

# ---------- Part 1: classify formulas ----------
SYMBOLS = ["P", "Q", "R", "S"]

FORMULAS = [
    ("1. (P -> Q) & (~R -> S)",
     lambda m: implies(m["P"], m["Q"]) and implies(not m["R"], m["S"])),
    ("2. (P -> Q) & (R -> S)",
     lambda m: implies(m["P"], m["Q"]) and implies(m["R"], m["S"])),
    ("3. (P v Q) & ~(P & Q)",
     lambda m: (m["P"] or m["Q"]) and not (m["P"] and m["Q"])),
    ("4. P <-> (Q & R)",
     lambda m: iff(m["P"], m["Q"] and m["R"])),
    ("5. P <-> Q",
     lambda m: iff(m["P"], m["Q"])),
    ("6. P <-> ((Q & R) & (~R -> S))",
     lambda m: iff(m["P"], (m["Q"] and m["R"]) and implies(not m["R"], m["S"]))),
    ("7. (P -> Q) v (Q -> P)",
     lambda m: implies(m["P"], m["Q"]) or implies(m["Q"], m["P"])),
    ("8. (P & Q) & (~P v ~Q)",
     lambda m: (m["P"] and m["Q"]) and (not m["P"] or not m["Q"])),
    ("9. (P <-> Q) & (P -> ~Q)",
     lambda m: iff(m["P"], m["Q"]) and implies(m["P"], not m["Q"])),
]

def classify(formula):
    total = 0
    true_count = 0
    for m in models(SYMBOLS):
        total += 1
        if formula(m):
            true_count += 1
    if true_count == total:
        verdict = "Valid"
    elif true_count == 0:
        verdict = "Unsatisfiable (invalid)"
    else:
        verdict = "Neither (satisfiable, not valid)"
    return true_count, total, verdict

print("PART 1: Truth-table classification")
print("-" * 70)
for name, formula in FORMULAS:
    true_count, total, verdict = classify(formula)
    print(f"{name:<34} true in {true_count:>2}/{total:<2} rows  ->  {verdict}")
print()

# ---------- Part 2: TT-Entails ----------
KB_SYMBOLS = ["P", "Q", "R"]

def kb(m):
    return iff(m["P"], m["Q"]) and (m["Q"] or m["R"]) and implies(not m["P"], m["R"])

print("PART 2: Knowledge base  KB = (P <-> Q) & (Q v R) & (~P -> R)")
print()
WIDTHS = [6, 6, 6, 9, 9, 9, 6]
print("".join(f"{h:<{w}}" for h, w in zip(["P", "Q", "R", "P<->Q", "QvR", "~P->R", "KB"], WIDTHS)))
for m in models(KB_SYMBOLS):
    p, q, r = m["P"], m["Q"], m["R"]
    row = [p, q, r, iff(p, q), q or r, implies(not p, r), kb(m)]
    print("".join(f"{'T' if v else 'F':<{w}}" for v, w in zip(row, WIDTHS)))
print()

def tt_check_all(kb_fn, alpha_fn, symbols, model):
    if not symbols:
        if kb_fn(model):
            return alpha_fn(model)
        return True
    first, rest = symbols[0], symbols[1:]
    return (tt_check_all(kb_fn, alpha_fn, rest, {**model, first: True}) and
            tt_check_all(kb_fn, alpha_fn, rest, {**model, first: False}))

def tt_entails(kb_fn, alpha_fn, symbols):
    return tt_check_all(kb_fn, alpha_fn, symbols, {})

QUERIES = [
    ("P", lambda m: m["P"]),
    ("Q v R", lambda m: m["Q"] or m["R"]),
    ("R", lambda m: m["R"]),
]

for text, alpha in QUERIES:
    result = tt_entails(kb, alpha, KB_SYMBOLS)
    print(f"Does KB entail {text}?  {'Yes' if result else 'No'}")
