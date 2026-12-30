"""ข้อ 5 — Only 67.5 is more than 50. The answer is the option number.

``check`` divides exactly; o lists ten times the dividends."""
from fractions import Fraction

PARAMS = {'o': (415, 675, 405, 305, 275)}
ANSWER = 2
VARIANTS = [{'o': (415, 405, 305, 675, 275)}]


def solve(o=(415, 675, 405, 305, 275)):
    return next(k for k, t in enumerate(o, 1) if t > 500)


def check(o=(415, 675, 405, 305, 275)):
    fit = [k for k, t in enumerate(o) if Fraction(t, 10) / 50 > 1]
    return fit[0] + 1 if len(fit) == 1 else None

