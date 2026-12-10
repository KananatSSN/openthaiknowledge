"""ข้อ 15 — the magic sum is 3 · 59 = 177: e = 113, b = 71, a = 5, c = 29, d = 89, all prime (statement 1); 113 > 101, e > d, the sum is
307 and their gcd is 1, so the others fail.

The answer is the true statement (a tuple if several, 0 if none). ``g`` = (top-left, top-right, centre, bottom-left). ``solve`` uses
the magic sum; ``check`` solves the square's equations with numpy."""

PARAMS = {'g': (47, 17, 59, 101)}
ANSWER = 1
VARIANTS = [{'g': (8, 6, 5, 4)}, {'g': (31, 13, 43, 73)}, {'g': (11, 7, 37, 67)}]


def solve(g=(47, 17, 59, 101)):
    from math import gcd
    tl, tr, c0, bl = g
    S = 3 * c0
    e = S - tl - tr
    b = S - tl - c0
    a = S - bl - b
    c = S - tl - bl
    d = S - tr - b
    v = (a, b, c, d, e)
    prime = lambda x: x > 1 and all(x % q for q in range(2, int(x ** 0.5) + 1))
    g5 = 0
    for x in v:
        g5 = gcd(g5, x)
    sts = [all(prime(x) for x in v), max(v + g) == bl, a < c < b < e < d, sum(v) == 305, g5 == 15]
    good = [i + 1 for i, s in enumerate(sts) if s]
    return good[0] if len(good) == 1 else (tuple(good) if good else 0)


def check(g=(47, 17, 59, 101)):
    import numpy as np
    from math import gcd
    tl, tr, c0, bl = g
    # unknowns a, b, c, d, e, S
    rows = [([0, 0, 0, 0, 1, -1], -tl - tr), ([0, 0, 1, 1, 0, -1], -c0), ([1, 1, 0, 0, 0, -1], -bl),
            ([0, 0, 1, 0, 0, -1], -tl - bl), ([1, 0, 0, 0, 1, -1], -c0), ([0, 1, 0, 1, 0, -1], -tr),
            ([0, 1, 0, 0, 0, -1], -tl - c0), ([0, 0, 0, 0, 0, -1], -tr - c0 - bl)]
    sol = np.linalg.lstsq(np.array([r for r, _ in rows], float), np.array([v for _, v in rows], float), rcond=None)[0]
    a, b, c, d, e = (int(round(x)) for x in sol[:5])
    v = (a, b, c, d, e)
    prime = lambda x: x > 1 and all(x % q for q in range(2, x))
    sts = [all(prime(x) for x in v), max(v + g) == bl, sorted(v) == [a, c, b, e, d] and len(set(v)) == 5, a + b + c + d + e == 305,
           gcd(gcd(gcd(a, b), gcd(c, d)), e) == 15]
    good = [i + 1 for i, s in enumerate(sts) if s]
    return good[0] if len(good) == 1 else (tuple(good) if good else 0)
