"""ชุดเสริม ข้อ 3 — red r, blue 2r, green r + 6, so x = 4r + 6 and red + green = 2r + 6 = (x − 6)/2 + 6 (option 1).

The answer is the matching option. ``r`` is a sample number of red balls. ``check`` evaluates every option at that sample."""

from fractions import Fraction

PARAMS = {'r': 5}
ANSWER = 1
VARIANTS = [{'r': 3}, {'r': 10}, {'r': 1}]


def solve(r=5):
    x = 4 * r + 6
    target = 2 * r + 6
    opts = [Fraction(x - 6, 2) + 6, Fraction(x + 6, 2) + 6, Fraction(x - 6, 2) + 2, Fraction(x - 6, 4) + 4]
    ok = [i + 1 for i, o in enumerate(opts) if o == target]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(r=5):
    balls = ["r"] * r + ["b"] * (2 * r) + ["g"] * (r + 6)
    x = len(balls)
    target = balls.count("r") + balls.count("g")
    opts = [(x - 6) / 2 + 6, (x + 6) / 2 + 6, (x - 6) / 2 + 2, (x - 6) / 4 + 4]
    ok = [i + 1 for i, o in enumerate(opts) if abs(o - target) < 1e-9]
    return ok[0] if len(ok) == 1 else tuple(ok)
