"""ข้อ 5 — x² + (x + 2)² = (2x − 2)² gives 2x² − 12x = 0, so Koi is 6.

The answer is Koi's age. ``check`` searches whole ages."""

from fractions import Fraction

PARAMS = {'older': 2, 'k': 2, 'less': 2}
ANSWER = 6
VARIANTS = [{'older': 1, 'less': 1}, {'older': 3, 'less': 3}, {'older': 4, 'less': 4}]


def solve(older=2, k=2, less=2):
    import math
    a = 1 + 1 - k * k
    b = 2 * older + 2 * k * less
    c = older * older - less * less
    if a == 0:
        return Fraction(-c, b)
    r = [(-b + s * math.sqrt(b * b - 4 * a * c)) / (2 * a) for s in (1, -1)]
    pos = [x for x in r if x > 0]
    return round(pos[0]) if len(pos) == 1 and abs(pos[0] - round(pos[0])) < 1e-9 else (pos[0] if len(pos) == 1 else None)


def check(older=2, k=2, less=2):
    hits = [x for x in range(1, 500) if x * x + (x + older) ** 2 == (k * x - less) ** 2]
    return hits[0] if len(hits) == 1 else None
