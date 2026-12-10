"""ข้อ 1.17 — with a ⊕ b = bᵃ: 3 ⊕ 2 = 8, 1 ⊕ 8 = 8, 2 ⊕ 8 = 64; 1 ⊕ 2 = 2, 2 ⊕ 2 = 4, 4 ⊕ 2 = 16: 64/16 = 4.

The answer is the quotient. ``check`` uses repeated multiplication."""

from fractions import Fraction

PARAMS = {'t': (2, 1, 3, 2), 'u': (1, 2, 2, 2)}
ANSWER = 4
VARIANTS = [{'t': (2, 1, 3, 3)}, {'u': (1, 3, 2, 2)}, {'t': (3, 1, 3, 2)}]


def solve(t=(2, 1, 3, 2), u=(1, 2, 2, 2)):
    op = lambda a, b: b ** a
    num = op(t[0], op(t[1], op(t[2], t[3])))
    den = op(op(op(u[0], u[1]), u[2]), u[3])
    v = Fraction(num, den)
    return int(v) if v.denominator == 1 else float(v)


def check(t=(2, 1, 3, 2), u=(1, 2, 2, 2)):
    def op(a, b):
        r = 1
        for _ in range(a):
            r *= b
        return r
    num = op(t[0], op(t[1], op(t[2], t[3])))
    den = op(op(op(u[0], u[1]), u[2]), u[3])
    v = Fraction(num, den)
    return int(v) if v.denominator == 1 else float(v)
