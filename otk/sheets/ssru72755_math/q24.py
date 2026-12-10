"""ข้อ 7 — a field with 121 elements: Z₁₁[x]/⟨x² + c⟩ (c = 1); −1 is not a square mod 11 (11 ≡ 3 mod 4), so x² + 1 is irreducible.

The answer is ("field", size). ``solve`` uses Euler's criterion; ``check`` builds the quotient and inverts every nonzero element.
"""

PARAMS = {"p": 11, "c": 1}
ANSWER = ("field", 121)
VARIANTS = [{"c": 2}, {"c": 3}, {"p": 7}]


def solve(p=11, c=1):
    nonsquare = pow(-c % p, (p - 1) // 2, p) == p - 1
    return ("field" if nonsquare else "not a field", p * p)


def check(p=11, c=1):
    els = [(a, b) for a in range(p) for b in range(p)]

    def mul(u, v):
        return ((u[0] * v[0] - c * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    field = all(any(mul(u, v) == (1, 0) for v in els) for u in els if u != (0, 0))
    return ("field" if field else "not a field", len(els))
