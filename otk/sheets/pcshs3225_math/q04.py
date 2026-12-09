"""ข้อ 1.4 — greedy: 8/9 − 1/2 = 7/18, 7/18 − 1/3 = 1/18, so 8/9 = 1/2 + 1/3 + 1/18 and a + b + c = 23.

The answer is a + b + c (a tuple if several splits exist). ``solve`` is the Egyptian greedy method; ``check`` lists every split into
three different unit fractions."""

from fractions import Fraction

PARAMS = {'p': 8, 'q': 9}
ANSWER = 23
VARIANTS = [{'p': 6, 'q': 7}, {'p': 9, 'q': 10}, {'p': 11, 'q': 13}]


def solve(p=8, q=9):
    import math
    x, out = Fraction(p, q), []
    for _ in range(3):
        d = math.ceil(1 / x) if len(out) < 2 else None
        if d is None:
            assert x.numerator == 1
            out.append(x.denominator)
            break
        out.append(d)
        x -= Fraction(1, d)
    return sum(out)


def check(p=8, q=9):
    out = set()
    x = Fraction(p, q)
    for a in range(2, 50):
        for b in range(a + 1, 2000):
            r = x - Fraction(1, a) - Fraction(1, b)
            if r > 0 and r.numerator == 1 and r.denominator > b:
                out.add(a + b + r.denominator)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
