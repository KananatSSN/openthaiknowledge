"""ข้อ 27 — (t + 1)² = 4(3t − 2) is t² − 10t + 9 = 0, so t = 1 or 9 and the sum is 10.

The sequence is a, t + p, qt + s. ``check`` finds both roots and tests the common ratio."""
import math

PARAMS = {'a': 4, 'p': 1, 'q': 3, 's': -2}
ANSWER = 10
VARIANTS = [{'p': 2}, {'a': 2, 'p': 0, 'q': 4, 's': -6}, {'a': 9, 'p': 3, 'q': 2, 's': 0}]


def solve(a=4, p=1, q=3, s=-2):
    return a * q - 2 * p                         # Vieta


def check(a=4, p=1, q=3, s=-2):
    half, prod = (a * q - 2 * p) / 2, p * p - a * s
    d = math.sqrt(half * half - prod)
    roots = [half - d, half + d]
    for t in roots:
        assert math.isclose((t + p) / a, (q * t + s) / (t + p))
    return sum(roots)
