"""ข้อ 1.11 — a 3 m strip inside the 40 × 80 plot covers 3200 − 34 × 74 = 684 m², against 2516: 171 : 629.

The answer is (strip, rest) in lowest terms. ``check`` counts square metres."""

from fractions import Fraction

PARAMS = {'w': 40, 'ln': 80, 's': 3}
ANSWER = (171, 629)
VARIANTS = [{'s': 5}, {'w': 30}, {'w': 20, 'ln': 50, 's': 2}]
NOTE = 'The strip is read as inside the plot (outside gives no choice).'


def solve(w=40, ln=80, s=3):
    inner = (w - 2 * s) * (ln - 2 * s)
    q = Fraction(w * ln - inner, inner)
    return (q.numerator, q.denominator)


def check(w=40, ln=80, s=3):
    strip = sum(1 for x in range(ln) for y in range(w) if x < s or y < s or x >= ln - s or y >= w - s)
    q = Fraction(strip, w * ln - strip)
    return (q.numerator, q.denominator)
