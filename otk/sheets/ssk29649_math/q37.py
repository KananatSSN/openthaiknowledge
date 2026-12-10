"""ข้อ 2.2 — 1050 blue and 450 others; when blue is 55% of the shelf it equals 0.55(b + 450), so b = 550.

The answer is the blue books left. ``check`` sells one at a time."""

from fractions import Fraction

PARAMS = {'n': 1500, 'blue': 70, 'black': 13, 'after': 55}
ANSWER = 550
VARIANTS = [{'after': 60}, {'blue': 60, 'after': 40}, {'n': 3000}]


def solve(n=1500, blue=70, black=13, after=55):
    other = Fraction(n * (100 - blue), 100)
    v = after * other / (100 - after)
    return int(v) if v.denominator == 1 else float(v)


def check(n=1500, blue=70, black=13, after=55):
    b = n * blue // 100
    other = n - b
    while b * 100 > after * (b + other):
        b -= 1
    return b if b * 100 == after * (b + other) else None
