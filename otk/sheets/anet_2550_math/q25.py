"""ข้อ 25 — s = 2, so 13 has z = 1.5 and 8 has z = −1: 6.68 + 15.87 = 22.55%.

``hi`` and ``lo`` are the 13 and 8. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'hi': 13, 'lo': 8}
ANSWER = 22.55
TOL = 0.02
VARIANTS = [{'hi': 12}, {'lo': 7.5}, {'hi': 11.5, 'lo': 7}]
TABLE = {0.75: 0.2734, 1: 0.3413, 1.25: 0.3944, 1.5: 0.4332}


def solve(hi, lo):
    return 100 * (0.5 - TABLE[(hi - 10) / 2]) + 100 * (0.5 - TABLE[(10 - lo) / 2])


def check(hi, lo):
    under = lambda x: 50 * (1 + math.erf((x - 10) / 2 / math.sqrt(2)))
    return 100 - under(hi) + under(lo)
