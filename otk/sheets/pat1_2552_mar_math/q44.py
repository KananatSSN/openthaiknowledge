"""ข้อ 44 — 140.6 and 159.4 have z = ∓1.88, so the mean is 150 and s = 5. From z = 1 to z = 2: 47.72 − 34.13 = 13.59%.

``lo`` and ``hi`` are the 155 and 160. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'lo': 155, 'hi': 160}
ANSWER = 13.59
TOL = 0.05
VARIANTS = [{'hi': 155.6}, {'lo': 155.6}, {'lo': 150, 'hi': 155}]
TABLE = {0: 0, 1.0: 0.3413, 1.12: 0.3686, 1.88: 0.4699, 2.0: 0.4772}


def solve(lo, hi):
    mean = (140.6 + 159.4) / 2
    s = (159.4 - mean) / 1.88
    area = lambda x: TABLE[round((x - mean) / s, 2)]
    return 100 * (area(hi) - area(lo))


def check(lo, hi):
    under = lambda x, s: (1 + math.erf((x - 150) / s / math.sqrt(2))) / 2
    a, b = 1.0, 50.0
    for _ in range(100):
        s = (a + b) / 2
        a, b = (s, b) if under(140.6, s) < 0.0301 else (a, s)
    return 100 * (under(hi, a) - under(lo, a))
