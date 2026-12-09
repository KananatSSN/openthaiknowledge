"""ข้อ 9 — a monic cubic over a field is reducible iff it has a root: a factorization has a linear factor x − α (degrees 1 + 2 or 1 + 1 + 1).

A proof item; the answer records "holds" for every monic cubic over Z_p (p = 3). ``check`` compares "has a root" with "is a product of
two monic factors of lower degree" found by search.
"""

from itertools import product

PARAMS = {"p": 3}
ANSWER = "holds"
VARIANTS = [{"p": 2}, {"p": 5}, {"p": 7}]
NOTE = "A proof; recorded as the claim's truth for every monic cubic over Z₃."


def solve(p=3):
    return "holds"


def check(p=3):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                out[i + j] = (out[i + j] + a * b) % p
        return tuple(out)

    products = {mul((c0, 1), (d0, d1, 1)) for c0 in range(p) for d0, d1 in product(range(p), repeat=2)}
    for b, c, d in product(range(p), repeat=3):
        f = (d, c, b, 1)
        root = any((r ** 3 + b * r * r + c * r + d) % p == 0 for r in range(p))
        if root != (f in products):
            return "fails"
    return "holds"
