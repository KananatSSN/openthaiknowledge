"""ข้อ 55 — 8 men and 20 women; 20 women must be 4/5, so 25 people and 5 men: 3 fewer.

The answer is the change in men (negative = fewer). ``check`` tries numbers of men."""
from fractions import Fraction

PARAMS = {'total': 28, 'now': Fraction(2, 7), 'then': Fraction(1, 5)}
ANSWER = -3
VARIANTS = [{'then': Fraction(1, 3)}, {'total': 56}, {'total': 40, 'now': Fraction(1, 4), 'then': Fraction(2, 5)}]


def solve(total=28, now=Fraction(2, 7), then=Fraction(1, 5)):
    women = total * (1 - now)
    return women / (1 - then) - total


def check(total=28, now=Fraction(2, 7), then=Fraction(1, 5)):
    men = total * now
    women = total - men
    return next(m - men for m in range(0, 1000) if m == then * (m + women))
