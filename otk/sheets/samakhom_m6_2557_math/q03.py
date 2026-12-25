"""ข้อ 3 — each term is 1/√k − 1/√(k + 1), so the sum from k = 2 is 1/√2.

``start`` is the 2. ``check`` adds many terms and allows for the tail, which goes down like 1/√n."""
import math

PARAMS = {'start': 2}
ANSWER = 1 / math.sqrt(2)
TOL = 1e-6
VARIANTS = [{'start': 1}, {'start': 3}, {'start': 9}]


def solve(start):
    return 1 / math.sqrt(start)


def check(start):
    total, at = 0, {}
    for k in range(start, 60001):
        total += (math.sqrt(k + 1) - math.sqrt(k)) / math.sqrt(k * k + k)
        if k in (30000, 60000):
            at[k] = total
    r = math.sqrt(60001 / 30001)
    return (r * at[60000] - at[30000]) / (r - 1)
