"""ข้อ 24 — the first mark is 19.6 above the mean. P₉₈.₃ has z = 2.12, only 10.6 above it: ก is wrong and ข right.

``percent`` and ``s2`` are the 98.3 and 5. The answer is (ก, ข). ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'percent': 98.3, 's2': 5}
ANSWER = (False, True)
VARIANTS = [{'s2': 10}, {'percent': 93.7}, {'percent': 93.7, 's2': 20}]
TABLE = {1.53: 0.4370, 1.96: 0.4750, 2.12: 0.4830, 2.35: 0.4906}


def solve(percent, s2):
    z = next(k for k, v in TABLE.items() if abs(50 + 100 * v - percent) < 1e-9)
    return 1.96 * 10 < z * s2, 1.96 < z


def check(percent, s2):
    under = lambda x, s: 50 * (1 + math.erf(x / s / math.sqrt(2)))
    # compare the parts of the group below the marks
    return under(19.6, s2) < percent, under(19.6, 10) < percent
