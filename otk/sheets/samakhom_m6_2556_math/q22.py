"""ข้อ 22 — 166 has z = −2 and 178 has z = 1: 3s = 12, s = 4 and the mean is 174.

``low`` and ``high`` are the heights. The answer is (mean, standard deviation). ``check`` computes the normal curve."""
import math

PARAMS = {'low': 166, 'high': 178}
ANSWER = (174, 4)
TOL = 0.02
VARIANTS = [{'low': 150, 'high': 165}, {'high': 169}, {'low': 160, 'high': 181}]


def solve(low, high):
    s = (high - low) / 3
    return low + 2 * s, s


def check(low, high):
    def z(part):                                          # with this part above it
        a, b = -5.0, 5.0
        for _ in range(100):
            m = (a + b) / 2
            a, b = (m, b) if 0.5 * (1 - math.erf(m / math.sqrt(2))) > part else (a, m)
        return a
    p, q = z(0.9772), z(0.1587)
    s = (high - low) / (q - p)
    return low - p * s, s
