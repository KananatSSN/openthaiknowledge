"""ข้อ 42 — x ≤ −2 or x ≥ 2, so |x| − 1 ≥ 1 always; x = −2 breaks ก, ข and ง.

x² > m; the answer lists what holds for every such x. ``check`` scans the integers."""
import math

PARAMS = {'m': 3}
ANSWER = 'ค'
VARIANTS = [{'m': 5}, {'m': 8}, {'m': 20}]


def solve(m=3):
    least = math.isqrt(m) + 1                    # smallest |x|
    truth = {'ก': -least - 10 + 2 > 0, 'ข': least - 2 > 0 and -least - 2 > 0, 'ค': least - 1 > 0,
             'ง': (-least) ** 3 > 3}
    return ', '.join(k for k, t in truth.items() if t)


def check(m=3):
    xs = [x for x in range(-60, 61) if x * x > m]
    truth = {'ก': all(x + 2 > 0 for x in xs), 'ข': all(x - 2 > 0 for x in xs),
             'ค': all(abs(x) - 1 > 0 for x in xs), 'ง': all(x ** 3 > 3 for x in xs)}
    return ', '.join(k for k, t in truth.items() if t)
