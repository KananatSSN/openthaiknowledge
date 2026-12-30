"""ข้อ 20 — f(I + T + M) = 1, f(T + M + C) = 9, f(M + C + I) = 3 and f(C + I + T) = 7: none of the four chains is right.

``check`` searches the numbers up to 8; k is added inside every f."""
from itertools import product

PARAMS = {'k': 0}
ANSWER = 'E'
VARIANTS = [{'k': 1}]


def solve(k=0):
    # exponents with the units 1, 3, 7, 9
    i, t, m, c = 0, 1, 3, 2
    v = [pow(3, s + k, 10) for s in (i + t + m, t + m + c, m + c + i, c + i + t)]
    chains = ((v[0], v[1], v[2]), (v[1], v[2], v[3]), (v[2], v[3], v[0]), (v[3], v[0], v[1]))
    return ', '.join(k for k, (x, y, z) in zip('ABCD', chains) if x < y < z) or 'E'


def check(k=0):
    f = [int(str(3 ** n)[-1]) for n in range(25)]
    g = f[k:]
    good = dict.fromkeys('ABCD', True)
    for i, t, m, c in product(range(1, 9), repeat=4):
        if f[i] < f[t] < f[m] < f[c]:
            good['A'] &= g[i + t + m] < g[t + m + c] < g[m + c + i]
            good['B'] &= g[t + m + c] < g[m + c + i] < g[c + i + t]
            good['C'] &= g[m + c + i] < g[c + i + t] < g[i + t + m]
            good['D'] &= g[c + i + t] < g[i + t + m] < g[t + m + c]
    return ', '.join(k for k, ok in good.items() if ok) or 'E'
