"""ข้อ 21 — f(I + T) = 3, f(T + M) = 1, f(M + C) = 3 and f(C + I) = 9, so statements 2 and 3 are true.

``check`` searches the numbers up to 8; k is added inside every f."""
from itertools import product

PARAMS = {'k': 0}
ANSWER = (2, 3)
VARIANTS = [{'k': 1}]


def solve(k=0):
    i, t, m, c = 0, 3, 1, 2                                 # exponents with the units 1, 3, 7, 9
    a, b, d, e = (pow(7, s + k, 10) for s in (i + t, t + m, m + c, c + i))
    return tuple(n for n, ok in enumerate((a < b, d < e, a == d, b == e), 1) if ok)


def check(k=0):
    f = [int(str(7 ** n)[-1]) for n in range(25)]
    g, good = f[k:], {1, 2, 3, 4}
    for i, t, m, c in product(range(1, 9), repeat=4):
        if f[i] < f[t] < f[m] < f[c]:
            now = {1: g[i + t] < g[t + m], 2: g[m + c] < g[c + i], 3: g[i + t] == g[m + c], 4: g[t + m] == g[c + i]}
            good &= {n for n, ok in now.items() if ok}
    return tuple(sorted(good))

