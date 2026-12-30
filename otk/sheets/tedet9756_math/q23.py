"""ข้อ 23 — A gives 6 and both give 10.8 litres a minute, so B gives 4.8.

``check`` fills in litres step by step; v is the 84 litres."""
from fractions import Fraction

PARAMS = {'v': 84}
ANSWER = 625
VARIANTS = [{'v': 80}]


def solve(v=84):
    both = Fraction(v - 30, 5)
    return 3000 / (both - 6)


def check(v=84):
    tap_a = Fraction(100 * 150 * 2, 1000 * 5)
    tap_b = Fraction(v, 5) - 2 * tap_a
    assert 5 * tap_a + 5 * (tap_a + tap_b) == v
    return Fraction(10 * 15 * 20) / tap_b

