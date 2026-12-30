"""ข้อ 7 — a ⊗ b + 1 = (a + 1)(b + 1), so n + 1 = 2 · 3/2 · 4/3 · … · 2555/2554 = 2555 and n = 2554 with the digit sum 16.

``check`` works through the operations; last is the 2554."""
from fractions import Fraction

PARAMS = {'last': 2554}
ANSWER = 16
VARIANTS = [{'last': 199}]


def solve(last=2554):
    return sum(map(int, str(last)))


def check(last=2554):
    n = Fraction(1)
    for k in range(2, last + 1):
        b = Fraction(1, k)
        n = n * b + n + b
    return sum(map(int, str(n)))

