"""ข้อ 4 — The period has three digits right after 21.3…, so 999x ends. The answer is the option number.

``check`` tests which multiple has a finite decimal; o lists the factors, with 0 for the last option."""
from fractions import Fraction

PARAMS = {'o': (990, 999, 10000, 9999, 0)}
ANSWER = 2
VARIANTS = [{'o': (990, 9999, 10000, 999, 0)}]


def solve(o=(990, 999, 10000, 9999, 0)):
    return o.index(10 ** 3 - 1) + 1


def check(o=(990, 999, 10000, 9999, 0)):
    x = Fraction(213, 10) + Fraction(804, 9990)
    def ends(v):
        d = v.denominator
        for p in (2, 5):
            while d % p == 0:
                d //= p
        return d == 1
    ok = [k for k, f in enumerate(o, 1) if ends(f * x if f else 10000 * x - x / 10 * x)]
    return ok[0] if len(ok) == 1 else None

