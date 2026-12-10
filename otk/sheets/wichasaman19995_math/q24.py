"""ข้อ 24 — z runs from −1 to 1.5. The figure gives 0.0668 beyond z = 1.5 (left of 40) and 0.3413 for
0 < z < 1 (55 to 65), so the share is 0.3413 + (0.5 − 0.0668) = 0.7745: 77.45%.

Figure reading: area 0.0668 to the left of 40 (z = −1.5); area 0.3413 between 55 and 65 (z = 0 to 1).
The answer is the percentage between lo and hi from that table. ``check`` subtracts both tails from 1,
and confirms against the exact normal curve to the table's rounding."""

import math

TABLE = {1.0: 0.3413, 1.5: 0.5 - 0.0668}        # area from 0 to z
PARAMS = {'lo': 45, 'hi': 70, 'mu': 55, 'sigma': 10}
ANSWER = 77.45
VARIANTS = [{'hi': 65}, {'lo': 55}, {'lo': 40}, {'lo': 65}]


def _between0(z):
    return math.copysign(TABLE[abs(z)], z) if z else 0.0


def solve(lo=45, hi=70, mu=55, sigma=10):
    z1, z2 = (lo - mu) / sigma, (hi - mu) / sigma
    return round(100 * (_between0(z2) - _between0(z1)), 2)


def check(lo=45, hi=70, mu=55, sigma=10):
    below = lambda z: 0.5 + _between0(z)                       # P(Z < z) from the table
    share = 1 - below((lo - mu) / sigma) - (1 - below((hi - mu) / sigma))
    exact = 0.5 * (math.erf((hi - mu) / sigma / math.sqrt(2)) - math.erf((lo - mu) / sigma / math.sqrt(2)))
    assert abs(exact - share) < 2e-4
    return round(100 * share, 2)
