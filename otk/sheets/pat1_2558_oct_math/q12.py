"""ข้อ 12 — among rational numbers P has only the root −½ and Q has ½ and −1. No common root (ก wrong); R(−1) is 0 > 0, false
(ข wrong); R(−½) is ⅛ > 0 (ค right): only ค.

The lists are the coefficients of P and Q. ``check`` tries every fraction with a denominator up to 16."""
from fractions import Fraction

PARAMS = {'P': (8, 0, -4, -1), 'Q': (8, 0, -8, 1, 1)}
ANSWER = 'ค'
VARIANTS = [{'P': (8, 0, -4, 1)}, {'Q': (8, 0, -8, -1, 1)}, {'P': (1, 1, 0, 0)}]


def solve(P, Q):
    def roots(c):
        c, found = list(c), set()
        while c[-1] == 0:
            c, found = c[:-1], found | {Fraction(0)}
        div = lambda n: [d for d in range(1, abs(n) + 1) if n % d == 0]
        for x in {Fraction(s * p, q) for p in div(c[-1]) for q in div(c[0]) for s in (1, -1)}:
            carry = 0
            for v in c:
                carry = carry * x + v
            if carry == 0:
                found.add(x)
        return found
    a, b = roots(P), roots(Q)
    R = lambda x: x > -1 and x != 0                      # x²(x + 1) > 0
    return ('ก' if a & b else '') + ('ข' if all(map(R, b)) else '') + ('ค' if all(map(R, a)) else '') or 'ไม่มี'


def check(P, Q):
    value = lambda c, x: sum(v * x ** (len(c) - 1 - i) for i, v in enumerate(c))
    xs = {Fraction(p, q) for q in range(1, 17) for p in range(-48, 49)}
    a, b = [x for x in xs if value(P, x) == 0], [x for x in xs if value(Q, x) == 0]
    R = lambda x: x ** 3 + x ** 2 > 0
    return (('ก' if any(x in b for x in a) else '') + ('ข' if all(R(x) for x in b) else '')
            + ('ค' if all(R(x) for x in a) else '')) or 'ไม่มี'
