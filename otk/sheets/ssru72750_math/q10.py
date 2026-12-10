"""ข้อ 10 — Z₅[x]/⟨x² + c⟩ (c = 2): −2 = 3 is not a square mod 5, so x² + 2 is irreducible and the quotient is a field of order 25.

The answer is ("field", order). ``solve`` uses Euler's criterion; ``check`` builds the quotient and inverts every nonzero element.
"""

PARAMS = {"c": 2}
ANSWER = ("field", 25)
VARIANTS = [{"c": 3}, {"c": 1}, {"c": 4}]


def solve(c=2):
    return ("field" if pow(-c % 5, 2, 5) == 4 else "not a field", 25)


def check(c=2):
    els = [(a, b) for a in range(5) for b in range(5)]

    def mul(u, v):
        return ((u[0] * v[0] - c * u[1] * v[1]) % 5, (u[0] * v[1] + u[1] * v[0]) % 5)

    field = all(any(mul(u, v) == (1, 0) for v in els) for u in els if u != (0, 0))
    return ("field" if field else "not a field", len(els))
