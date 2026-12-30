"""ข้อ 15 — 4r = 1 + 3r² gives r = 1 or 1/3, and different numbers leave 1/3.

``check`` searches whole numbers; c is the 3 in 3c."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 1 / 3
VARIANTS = [{'c': 4}]


def solve(c=3):
    # cr² − 4r + 1 = 0
    root = (16 - 4 * c) ** 0.5
    return sum(r for r in {(4 - root) / (2 * c), (4 + root) / (2 * c)} if r != 1)


def check(c=3):
    ratios = set()
    for t in range(-40, 41):
        for m in range(-40, 41):
            if t and m and t != m and m * m % t == 0:
                last = m * m // t
                if last not in (t, m) and t + c * last == 4 * m:
                    ratios.add(Fraction(m, t))
    return float(sum(ratios))
