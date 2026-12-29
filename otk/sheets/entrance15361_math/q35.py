"""ข้อ 35 — everyone is 2 years older: 16 sits where 14 did, at 50.4%; 14 is 2 years, one deviation, below it, at z = −0.99.

``check`` adds up the normal curve in thin strips."""
from math import erf, exp, pi, sqrt

PARAMS = {'s': 2, 'z': 0.01, 'low': 14, 'high': 16}
ANSWER = '50.4, 34.29'
VARIANTS = [{'low': 15}, {'low': 13}]


def _area(z):
    return erf(z / sqrt(2)) / 2


def solve(s=2, z=0.01, low=14, high=16):
    lower = z - (high - low) / s
    return f'{100 * (0.5 + _area(z)):.1f}, {100 * (_area(z) - _area(lower)):.2f}'


def check(s=2, z=0.01, low=14, high=16):
    mean = high - z * s

    def strip(a, b, n=20000):
        w = (b - a) / n
        return sum(exp(-((a + (i + 0.5) * w - mean) / s) ** 2 / 2) for i in range(n)) * w / (s * sqrt(2 * pi))
    return f'{100 * strip(mean - 12 * s, high):.1f}, {100 * strip(low, high):.2f}'
