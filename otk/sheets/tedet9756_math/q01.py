"""ข้อ 1 — a^(1/n) is not a^(2/(3n)). The answer is the option number.

``check`` computes both sides of every option; o is the order of the printed options."""
from math import sqrt

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 5
VARIANTS = [{'o': (0, 1, 4, 3, 2)}]


def solve(o=(0, 1, 2, 3, 4)):
    return o.index(4) + 1


def check(o=(0, 1, 2, 3, 4)):
    cube = lambda v: abs(v) ** (1 / 3) * (1 if v >= 0 else -1)
    true = (abs(cube(-8) + cube(8)) < 1e-9, abs(sqrt(1 / 9) - 1 / 3) < 1e-9, abs(cube(sqrt(64)) - 2) < 1e-9, abs(sqrt(9) - cube(27)) < 1e-9,
            all(abs(a ** (1 / n) - (a * a) ** (1 / (3 * n))) < 1e-9 for a in (2, 5) for n in (2, 3)))
    bad = [k for k, i in enumerate(o, 1) if not true[i]]
    return bad[0] if len(bad) == 1 else None

