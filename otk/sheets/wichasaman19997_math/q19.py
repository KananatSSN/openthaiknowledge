"""ข้อ 19 — with L = log x: L(8L − 16) = 10, so 4L² − 8L − 5 = 0 and L = 5/2 or −1/2. Only L = 5/2 keeps both
logarithms defined, so the solution set is {10^(5/2)} = {100√10}.

The answer is the tuple of solutions of log(log x) + log(k log x − c) = r. ``check`` scans log x for roots of
the original equation."""

import math

PARAMS = {'k': 8, 'c': 16, 'r': 1}
ANSWER = (100 * math.sqrt(10),)
TOL = 1e-7
VARIANTS = [{'c': 8}, {'k': 2, 'c': 3, 'r': 0}, {'k': 4, 'c': 2, 'r': 2}]


def solve(k=8, c=16, r=1):
    disc = c * c + 4 * k * 10 ** r                     # kL² − cL − 10ʳ = 0
    roots = [(c + s * math.sqrt(disc)) / (2 * k) for s in (1, -1)]
    return tuple(sorted(10 ** L for L in roots if L > 0 and k * L - c > 0))


def check(k=8, c=16, r=1):
    f = lambda L: math.log10(L) + math.log10(k * L - c) - r
    lo0 = max(0, c / k) + 1e-12
    found, L, step = [], lo0, 0.0005
    while L < 50:
        if f(L) * f(L + step) < 0:
            lo, hi = L, L + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            found.append(10 ** lo)
        L += step
    return tuple(found)
