"""ข้อ 33 — maths books are 30% of 800 = 240; selling s leaves 240 − s = 20% of 800 − s, so s = 100.

The answer is the number sold. ``check`` sells one at a time."""

from fractions import Fraction

PARAMS = {'n': 800, 'eng': 60, 'nov': 10, 'after': 20}
ANSWER = 100
VARIANTS = [{'eng': 40}, {'eng': 50}, {'n': 1000}]


def solve(n=800, eng=60, nov=10, after=20):
    maths = Fraction(n * (100 - eng - nov), 100)
    s = (maths * 100 - after * n) / (100 - after)
    return int(s) if s.denominator == 1 else float(s)


def check(n=800, eng=60, nov=10, after=20):
    maths = n * (100 - eng - nov) // 100
    s = 0
    while (maths - s) * 100 > after * (n - s):
        s += 1
    return s
