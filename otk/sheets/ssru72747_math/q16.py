"""ข้อ 12.2 — ∘(a⁻¹) = ∘(a): (a⁻¹)ᵏ = (aᵏ)⁻¹, which is e exactly when aᵏ is.

A proof item; the answer records "holds" for every element of S_n (n = 4) and of every group of order 6. ``check`` compares the orders
by iteration.
"""

from otk.sheets.ssru72745_math._grp import compose, inverse, order, symmetric, tables

PARAMS = {"n": 4}
ANSWER = "holds"
VARIANTS = [{"n": 3}, {"n": 5}, {"n": 2}]
NOTE = "A proof; recorded as the claim's truth in S₄ and in every group of order 6 (by enumeration)."


def solve(n=4):
    return "holds"


def check(n=4):
    e = tuple(range(n))

    def porder(a):
        k, x = 1, a
        while x != e:
            x, k = compose(x, a), k + 1
        return k

    ok = all(porder(a) == porder(inverse(a)) for a in symmetric(n))
    for T in tables(6):
        inv = [next(y for y in range(6) if T[x][y] == 0) for x in range(6)]
        ok = ok and all(order(T, x) == order(T, inv[x]) for x in range(6))
    return "holds" if ok else "fails"
