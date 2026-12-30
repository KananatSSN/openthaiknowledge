"""ข้อ 22 — T = S(100 + a)(100 − b)/10,000. The answer is the option number.

``check`` tries prices in each formula; o is the order of the five printed formulas."""
from fractions import Fraction

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 4
VARIANTS = [{'o': (3, 1, 2, 0, 4)}]


def solve(o=(0, 1, 2, 3, 4)):
    return o.index(3) + 1


def check(o=(0, 1, 2, 3, 4)):
    forms = (lambda S, T, a: 100 - 100 * T / S - a, lambda S, T, a: 100 - 100 * T / S + a,
             lambda S, T, a: 100 - 100 * T / (S * (100 + a)), lambda S, T, a: 100 - 10000 * T / (S * (100 + a)),
             lambda S, T, a: 100 + 10000 * T / (S * (100 - a)))
    def fits(f):
        for S in (200, 5000):
            for a in (10, 25):
                for b in (5, 20, 40):
                    tag = Fraction(S * (100 + a), 100)
                    if f(Fraction(S), tag - tag * b / 100, a) != b:
                        return False
        return True
    ok = [k for k, i in enumerate(o, 1) if fits(forms[i])]
    return ok[0] if len(ok) == 1 else None

