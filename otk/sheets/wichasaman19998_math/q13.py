"""ข้อ 13 — x² + 5x + 6 > 0 gives x < −3 or x > −2; x² + 5x − 24 < 0 gives −8 < x < 3. The integers are −7 … −4
and −1 … 2: 8.

The answer is how many integers satisfy lo < x(x + b) < hi. ``solve`` intersects the two quadratic
intervals; ``check`` tests every integer in a window."""

import math

PARAMS = {'b': 5, 'lo': -6, 'hi': 24}
ANSWER = 8
VARIANTS = [{'hi': 50}, {'lo': -4}, {'b': 2, 'lo': 0, 'hi': 35}]


def solve(b=5, lo=-6, hi=24):
    def roots(c):                                     # x² + bx − c = 0
        d = b * b + 4 * c
        return None if d < 0 else ((-b - math.sqrt(d)) / 2, (-b + math.sqrt(d)) / 2)
    out = roots(hi)
    inner = roots(lo)
    count = 0
    for x in range(math.floor(out[0]) - 1, math.ceil(out[1]) + 2):
        if out[0] < x < out[1] and (inner is None or not inner[0] <= x <= inner[1]):
            count += 1
    return count


def check(b=5, lo=-6, hi=24):
    return sum(1 for x in range(-1000, 1001) if lo < x * (x + b) < hi)
