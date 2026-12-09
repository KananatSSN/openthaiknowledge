"""ข้อ 18 — a field with 49 elements: Z₇[x]/⟨x² + c⟩ (c = 1) — x² + 1 has no root mod 7 (−1 is not a square mod 7), so it is irreducible
and the quotient is a field of 7² = 49 elements.

The answer is ("field", size). ``solve`` tests −c for a square root mod 7 (Euler's criterion); ``check`` builds the quotient ring
and checks that every nonzero element has an inverse.
"""

PARAMS = {"c": 1}
ANSWER = ("field", 49)
VARIANTS = [{"c": 2}, {"c": 3}, {"c": 6}]


def solve(c=1):
    square = pow(-c % 7, 3, 7) == 1 or -c % 7 == 0
    return ("not a field" if square else "field", 49)


def check(c=1):
    els = [(a, b) for a in range(7) for b in range(7)]             # a + bx, x² = −c

    def mul(u, v):
        return ((u[0] * v[0] - c * u[1] * v[1]) % 7, (u[0] * v[1] + u[1] * v[0]) % 7)

    field = all(any(mul(u, v) == (1, 0) for v in els) for u in els if u != (0, 0))
    return ("field" if field else "not a field", len(els))
