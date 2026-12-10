"""ข้อ 1.5 — −(3/4)x + 2/8 ≤ −x + 5/16 gives x/4 ≤ 1/16, x ≤ 1/4 (option 1); the others give x ≥ 1/8, x ≥ −4 and x ≥ 4.

Each option is ax + b ≤ cx + d. The answer is the option whose solutions are exactly x ≤ t. ``check`` samples points."""

from fractions import Fraction

PARAMS = {'opts': ((-0.75, 0.25, -1, 0.3125), (1, 0.75, 3, 0.5), (0.75, 4, 1, 5), (0.75, -4, 1, -5)), 't': 0.25}
ANSWER = 1
VARIANTS = [{'opts': ((1, 0.75, 3, 0.5), (-0.75, 0.25, -1, 0.3125), (0.75, 4, 1, 5), (0.75, -4, 1, -5))}, {'opts': ((1, 0.75, 3, 0.5), (0.75, 4, 1, 5), (0.75, -4, 1, -5), (-0.75, 0.25, -1, 0.3125))}, {'opts': ((0.75, 4, 1, 5), (1, 0.75, 3, 0.5), (-0.75, 0.25, -1, 0.3125), (0.75, -4, 1, -5))}]


def solve(opts=((-0.75, 0.25, -1, 0.3125), (1, 0.75, 3, 0.5), (0.75, 4, 1, 5), (0.75, -4, 1, -5)), t=0.25):
    out = []
    for i, (a, b, c, d) in enumerate(opts, 1):
        a, b, c, d = (Fraction(z).limit_denominator(1000) for z in (a, b, c, d))
        k = a - c                      # k x <= d - b
        if k > 0 and (d - b) / k == Fraction(t).limit_denominator(1000):
            out.append(i)
    assert len(out) == 1
    return out[0]


def check(opts=((-0.75, 0.25, -1, 0.3125), (1, 0.75, 3, 0.5), (0.75, 4, 1, 5), (0.75, -4, 1, -5)), t=0.25):
    xs = [t + j / 64 for j in range(-640, 641)]
    good = [i for i, (a, b, c, d) in enumerate(opts, 1)
            if all((a * x + b <= c * x + d + 1e-12) == (x <= t + 1e-12) for x in xs)]
    return good[0] if len(good) == 1 else None
