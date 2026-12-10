"""ข้อ 7 — 37/7 = 5 + 2/7 = 5 + 1/(3 + 1/2), so a + b + c = 10.

The answer is a + b + c. ``check`` searches small a, b, c."""

from fractions import Fraction

PARAMS = {'p': 37, 'q': 7}
ANSWER = 10
VARIANTS = [{'p': 52}, {'p': 30, 'q': 7}, {'p': 17, 'q': 5}]


def solve(p=37, q=7):
    x = Fraction(p, q)
    out = []
    for _ in range(3):
        a = x.numerator // x.denominator
        out.append(a)
        if x == a:
            break
        x = 1 / (x - a)
    assert len(out) == 3 and x == out[-1]
    return sum(out)


def check(p=37, q=7):
    sols = [a + b + c for a in range(1, 20) for b in range(1, 20) for c in range(2, 20) if Fraction(a) + 1 / (b + Fraction(1, c)) == Fraction(p, q)]
    return sols[0]
