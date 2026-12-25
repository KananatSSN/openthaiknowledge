"""ข้อ 17 — a range of [0, ∞) with f(−1) = 0 puts the vertex at (−1, 0); f(0) = 1 makes f(x) = (x + 1)², whose integral is 9.

``root`` is −1 and the limits are lo and hi. ``check`` searches a, b in quarters with zero discriminant and integrates by
Simpson's rule."""
from fractions import Fraction

PARAMS = {'root': -1, 'lo': -1, 'hi': 2}
ANSWER = 9
VARIANTS = [{'root': 1}, {'root': -2, 'hi': 4}, {'root': 2, 'lo': 0, 'hi': 3}]


def solve(root, lo, hi):
    return Fraction((hi - root) ** 3 - (lo - root) ** 3, 3 * root * root)


def check(root, lo, hi):
    found = []
    for i in range(1, 41):
        for j in range(-40, 41):
            a, b = Fraction(i, 4), Fraction(j, 4)
            f = lambda x: a * x * x + b * x + 1
            if b and f(root) == 0 and b * b == 4 * a:
                found.append((hi - lo) * (f(lo) + 4 * f(Fraction(lo + hi, 2)) + f(hi)) / 6)
    return found[0] if len(found) == 1 else None
