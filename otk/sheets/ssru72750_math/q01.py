"""ข้อ 1 — a ring: (R, +) abelian, (R, ·) a semigroup, distributive, with additive identity 0; a multiplicative identity (unity) is not
required: option (4) is false.

``solve`` reads the axioms; ``check`` tests each statement on the ring 2Z_n (even residues mod n = 12), which has no unity. The answer
is the tuple of false options.
"""

PARAMS = {"n": 12}
ANSWER = (4,)
VARIANTS = [{"n": 8}, {"n": 20}, {"n": 16}]


def solve(n=12):
    return (4,)


def check(n=12):
    R = sorted({2 * k % n for k in range(n)})
    stmts = {
        1: all((a + b) % n == (b + a) % n and (a + b) % n in R for a in R for b in R),
        2: all((a * b) % n in R and (a * b * c) % n == (a * (b * c)) % n for a in R for b in R for c in R),
        3: all(a * (b + c) % n == (a * b + a * c) % n for a in R for b in R for c in R),
        4: any(all(u * a % n == a for a in R) for u in R),
        5: all((a + 0) % n == a for a in R),
    }
    return tuple(k for k, v in stmts.items() if not v)
