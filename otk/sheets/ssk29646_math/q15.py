"""ข้อ 1.15 — vertex (−1, −3) gives y = a(x + 1)² − 3, and y(0) = a − 3 = −5 gives a = −2 (option 1).

The answer is the option. ``check`` tests each option's maximum and intercept."""

from fractions import Fraction

PARAMS = {'vx': -1, 'vy': -3, 'y0': -5}
ANSWER = 1
VARIANTS = [{'y0': -4}, {'vy': 3, 'y0': 1}, {'vx': 1, 'vy': 3, 'y0': 2}]
NOTE = 'Variants change the data so a different option (or none, 0) fits.'


def solve(vx=-1, vy=-3, y0=-5):
    a = y0 - vy - 0 if vx * vx == 1 else Fraction(y0 - vy, vx * vx)
    opts = [(-2, -1, -3), (-2, -1, 3), (-1, -1, -3), (-1, 1, 3)]
    hit = [i + 1 for i, (A, h, k) in enumerate(opts) if (A, h, k) == (a, vx, vy)]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)


def check(vx=-1, vy=-3, y0=-5):
    opts = [lambda x: -2 * (x + 1) ** 2 - 3, lambda x: -2 * (x + 1) ** 2 + 3, lambda x: -(x + 1) ** 2 - 3, lambda x: -(x - 1) ** 2 + 3]
    hit = []
    for i, f in enumerate(opts):
        xs = [vx + d / 100 for d in range(-300, 301)]
        top = max(xs, key=f)
        if abs(top - vx) < 1e-9 and abs(f(vx) - vy) < 1e-9 and abs(f(0) - y0) < 1e-9:
            hit.append(i + 1)
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)
