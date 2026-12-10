"""ข้อ 16.3 — the lattice of Z₂₂*'s subgroups is a diamond: {1} ⊂ ⟨21⟩, ⟨5⟩ ⊂ Z₂₂* (orders 1 < 2, 5 < 10).

A drawing item; the answer records the covering pairs by subgroup order. ``solve`` uses the divisor lattice of φ(n); ``check`` finds
covering inclusions among the brute-force subgroups.
"""

from ._units import phi, subgroups_brute

PARAMS = {"n": 22}
ANSWER = ((1, 2), (1, 5), (2, 10), (5, 10))
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]
NOTE = "A lattice drawing; recorded as its covering pairs (by subgroup order)."


def solve(n=22):
    f = phi(n)
    divs = [d for d in range(1, f + 1) if f % d == 0]

    def prime(k):
        return k > 1 and all(k % q for q in range(2, k))

    return tuple(sorted((d, e) for d in divs for e in divs if e % d == 0 and prime(e // d)))


def check(n=22):
    subs = [frozenset(s) for s in subgroups_brute(n)]
    return tuple(sorted((len(A), len(B)) for A in subs for B in subs if A < B and not any(A < C < B for C in subs)))
