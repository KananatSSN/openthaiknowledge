"""ข้อ 4 — ก 2ˣ = 2 or 1/4, so x = 1 or −2, neither in U; ข x = 2 is in U.

``check`` tries members of U, or whole numbers for the variant."""
from fractions import Fraction as F

PARAMS = {'step': 2}                            # U = {step · n}
ANSWER = 'ข'
VARIANTS = [{'step': 1}, {'step': 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(step=2):
    return _label(1 % step == 0, 2 % step == 0)


def check(step=2):
    U = range(step, 60, step)
    return _label(any(F(2) ** (2 * x + 3) - 18 * F(2) ** x + 4 == 0 for x in U),
                  any(x > 1 and (x + 2) * (x - 1) == 2 ** 2 for x in U))
