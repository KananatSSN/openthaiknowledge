"""ข้อ 2 — on (−1/2, 1): |x + 1| < 1/2 has no solution (ก, "false", is right); x = 3/4 breaks |x| < 1/2 (ข is wrong);
x = −1/4 breaks x² − x ≤ 0 (ค, "false", is right).

The universe is (lo, hi). ``solve`` compares intervals; ``check`` samples the universe."""
from fractions import Fraction

PARAMS = {'lo': Fraction(-1, 2), 'hi': 1}
ANSWER = 'กค'
VARIANTS = [{'lo': Fraction(-1, 4), 'hi': Fraction(1, 4)}, {'lo': 0, 'hi': Fraction(1, 2)}, {'lo': -1}, {'lo': Fraction(1, 4)}]


def solve(lo, hi):
    half = Fraction(1, 2)
    a = not (lo < -half and hi > -3 * half)
    b = -half <= lo and hi <= half
    c = not (lo >= 0 and hi <= 1)
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)


def check(lo, hi):
    xs = [lo + (hi - lo) * Fraction(k, 997) for k in range(1, 997)]
    a = not any(x != -1 and 1 / abs(x + 1) > 2 for x in xs)
    b = all(abs(x) < Fraction(1, 2) for x in xs)
    c = not all(x * x - x <= 0 for x in xs)
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t)
