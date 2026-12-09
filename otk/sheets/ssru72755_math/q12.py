"""ข้อ 2.2 — Ker φ ⊴ G₁: it is a subgroup, and φ(gkg⁻¹) = φ(g)eφ(g)⁻¹ = e.

A proof item; the answer records "holds" for every homomorphism from a group of order n (n = 6) to Z₂ and to Z₃. ``check`` enumerates
the tables of order n, every map with φ(e) = e that respects the operation, and tests its kernel.
"""

from itertools import product

from otk.sheets.ssru72745_math._grp import tables

PARAMS = {"n": 6}
ANSWER = "holds"
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 3}]
NOTE = "A proof; recorded as the claim's truth for every homomorphism from a group of order 6 to Z₂ or Z₃."


def solve(n=6):
    return "holds"


def check(n=6):
    for T in tables(n):
        inv = [next(y for y in range(n) if T[x][y] == 0) for x in range(n)]
        for m in (2, 3):
            for rest in product(range(m), repeat=n - 1):
                f = (0,) + rest
                if any(f[T[a][b]] != (f[a] + f[b]) % m for a in range(n) for b in range(n)):
                    continue
                K = {x for x in range(n) if f[x] == 0}
                if any(T[T[g][k]][inv[g]] not in K for g in range(n) for k in K):
                    return "fails"
    return "holds"
