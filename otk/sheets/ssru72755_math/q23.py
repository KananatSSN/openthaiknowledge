"""ข้อ 6.2 — over a field, mx + c (m ≠ 0) is irreducible: a factorization into non-units needs two factors of degree ≥ 1, total degree ≥ 2.

A proof item; the answer records "holds" for every mx + c over Z_p (p = 5). ``check`` searches factorizations into two non-constant
polynomials of degree ≤ 2.
"""

from itertools import product

PARAMS = {"p": 5}
ANSWER = "holds"
VARIANTS = [{"p": 2}, {"p": 3}, {"p": 7}]
NOTE = "A proof; recorded as the claim's truth for every linear polynomial over Z₅."


def solve(p=5):
    return "holds"


def check(p=5):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, u in enumerate(f):
            for j, v in enumerate(g):
                out[i + j] = (out[i + j] + u * v) % p
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return tuple(out)

    nonconst = [f for k in (2, 3) for f in product(range(p), repeat=k) if f[-1]]
    products = {mul(f, g) for f in nonconst for g in nonconst}
    return "holds" if not any((c, m) in products for m in range(1, p) for c in range(p)) else "fails"
