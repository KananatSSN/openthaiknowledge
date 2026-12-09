"""ข้อ 21 — |u − v|² = |u|² − |v|² means v·(u − v) = 0, which u = (1, 1), v = (1, 0) satisfy without being parallel: statement 4 is
false; the others follow from expanding the squares.

The answer is the false statement. ``r`` bounds the whole-number vectors ``check`` searches."""

PARAMS = {'r': 3}
ANSWER = 4
VARIANTS = [{'r': 2}, {'r': 4}, {'r': 5}]


def solve(r=3):
    u, v = (1, 1), (1, 0)
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
    d = (u[0] - v[0], u[1] - v[1])
    assert dot(d, d) == dot(u, u) - dot(v, v) and u[0] * v[1] - u[1] * v[0] != 0
    return 4


def check(r=3):
    import math
    from itertools import product
    vecs = [v for v in product(range(-r, r + 1), repeat=2) if any(v)]
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
    n = lambda a: math.sqrt(dot(a, a))
    par = lambda a, b: a[0] * b[1] - a[1] * b[0] == 0
    sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
    add = lambda a, b: (a[0] + b[0], a[1] + b[1])
    sts = [lambda u, v: n(sub(u, v)) != n(add(u, v)) or dot(u, v) == 0,
           lambda u, v: abs(n(sub(u, v)) - n(u) - n(v)) > 1e-9 or par(u, v),
           lambda u, v: dot(sub(u, v), sub(u, v)) != dot(u, u) + dot(v, v) or dot(u, v) == 0,
           lambda u, v: dot(sub(u, v), sub(u, v)) != dot(u, u) - dot(v, v) or par(u, v),
           lambda u, v: dot(add(u, v), add(u, v)) != dot(u, u) + dot(v, v) or dot(u, v) == 0]
    bad = [i + 1 for i, s in enumerate(sts) if not all(s(u, v) for u in vecs for v in vecs)]
    return bad[0] if len(bad) == 1 else tuple(bad)
