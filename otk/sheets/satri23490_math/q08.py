"""ข้อ 8 — the profit is 293461.50; Ken 0.22, Khun 8/25 = 0.32, Kin ¾ of 0.32 = 0.24: 0.78 shared, 0.22 = 11/50 left (statement 1).

The answer is the true statement. Money is in satang. ``check`` divides the profit in floats."""

from fractions import Fraction

PARAMS = {'cost': 57080175, 'income': 86426325, 'ken': (22, 100), 'khun': (8, 25), 'kin': (3, 4)}
ANSWER = 1
VARIANTS = [{'ken': (24, 100)}, {'khun': (2, 5)}, {'kin': (1, 2)}]


def solve(cost=57080175, income=86426325, ken=(22, 100), khun=(8, 25), kin=(3, 4)):
    P = Fraction(income - cost, 100)
    ken, khun = Fraction(*ken), Fraction(*khun)
    kin = khun * Fraction(*kin)
    rest = 1 - ken - khun - kin
    sts = [rest == Fraction(11, 50), khun * P == Fraction(9930768, 100), ken + kin > Fraction(1, 2), ken + khun + kin == Fraction(4, 5)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(cost=57080175, income=86426325, ken=(22, 100), khun=(8, 25), kin=(3, 4)):
    P = (income - cost) / 100
    a = ken[0] / ken[1] * P
    b = khun[0] / khun[1] * P
    c = b * kin[0] / kin[1]
    sts = [abs((P - a - b - c) / P - 0.22) < 1e-9, abs(b - 99307.68) < 1e-6, a + c > P / 2, abs((a + b + c) / P - 0.8) < 1e-9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
