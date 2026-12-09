"""ข้อ 8.3 — the subgroup lattice of Z₂ × Z₂₅ is the divisor lattice of 50: covers 1–2, 1–5, 2–10, 5–10, 5–25, 10–50, 25–50.

A drawing item; the answer records the covering pairs by order. ``check`` finds the covering inclusions among the brute-force subgroups.
"""

from ._zz import subgroups

PARAMS = {"m": 2, "n": 25}
ANSWER = ((1, 2), (1, 5), (2, 10), (5, 10), (5, 25), (10, 50), (25, 50))
VARIANTS = [{"m": 3, "n": 4}, {"m": 4, "n": 9}, {"m": 7, "n": 2}]
NOTE = "A lattice drawing; recorded as its covering pairs (by subgroup order)."


def solve(m=2, n=25):
    N = m * n
    divs = [d for d in range(1, N + 1) if N % d == 0]

    def prime(k):
        return k > 1 and all(k % q for q in range(2, k))

    return tuple(sorted((d, e) for d in divs for e in divs if e % d == 0 and prime(e // d)))


def check(m=2, n=25):
    subs = list(subgroups(m, n))
    return tuple(sorted((len(A), len(B)) for A in subs for B in subs if A < B and not any(A < C < B for C in subs)))
