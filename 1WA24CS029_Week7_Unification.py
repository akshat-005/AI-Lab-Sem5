# Unification in First-Order Logic
# UNIFY(x, y, theta) with UNIFY-VAR and the occur check (AIMA algorithm)
# Variables are lowercase names (x, y, z); constants and function names start with a capital.
# A compound term such as Mother(y) is stored as the tuple ("Mother", "y").

import re

FAILURE = None

def is_variable(t):
    return isinstance(t, str) and t[:1].islower()

def parse(text):
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|[(),]", text)
    pos = 0

    def term():
        nonlocal pos
        name = tokens[pos]
        pos += 1
        if pos < len(tokens) and tokens[pos] == "(":
            pos += 1
            args = [term()]
            while tokens[pos] == ",":
                pos += 1
                args.append(term())
            pos += 1                       # closing bracket
            return (name, *args)
        return name

    return term()

def show(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(show(a) for a in t[1:])})"
    return t

def substitute(t, theta):
    if is_variable(t):
        return substitute(theta[t], theta) if t in theta else t
    if isinstance(t, tuple):
        return (t[0], *[substitute(a, theta) for a in t[1:]])
    return t

def occurs(var, t, theta):
    if t == var:
        return True
    if is_variable(t) and t in theta:
        return occurs(var, theta[t], theta)
    if isinstance(t, tuple):
        return any(occurs(var, a, theta) for a in t[1:])
    return False

def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if is_variable(x) and x in theta:
        return unify(var, theta[x], theta)
    if occurs(var, x, theta):
        return FAILURE
    return {**theta, var: x}

def unify(x, y, theta):
    if theta is FAILURE:
        return FAILURE
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return FAILURE
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is FAILURE:
                return FAILURE
        return theta
    return FAILURE

def run(a_text, b_text):
    x, y = parse(a_text), parse(b_text)
    print(f"UNIFY( {show(x)} , {show(y)} )")
    theta = unify(x, y, {})
    if theta is FAILURE:
        print("Result: Unification FAILED")
    else:
        mgu = {v: show(substitute(v, theta)) for v in theta}
        print("MGU   : {" + ", ".join(f"{v}/{t}" for v, t in mgu.items()) + "}")
        print("Unified expression:", show(substitute(x, theta)))
    print()

tests = [
    ("Eats(x, Apple)", "Eats(Riya, y)"),
    ("Knows(John, x)", "Knows(y, Mother(y))"),
    ("P(x, F(y))", "P(A, F(G(z)))"),
    ("Knows(John, x)", "Knows(x, Elisabeth)"),   # fails: John vs Elisabeth
    ("P(x, H(y))", "P(A, F(z))"),                # fails: H vs F
    ("P(F(A), G(y))", "P(x, x)"),                # fails: F(A) vs G(y)
    ("P(x)", "P(F(x))"),                         # fails: occurs check
]

for a, b in tests:
    run(a, b)
