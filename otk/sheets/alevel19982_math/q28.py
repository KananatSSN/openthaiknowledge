"""ข้อ 28 — 8.86 and 8.90 stand at z = −0.5 and 0.5, so a = 8.88, b = 0.04 and a + 2b = 8.96.

``check`` inverts the exact normal distribution; the table rounds, hence ``TOL``."""
from statistics import NormalDist

PARAMS = {'lo': 8.86, 'hi': 8.90}
ANSWER = 8.96
VARIANTS = [{'lo': 8.84}, {'hi': 8.94}, {'lo': 19.9, 'hi': 20.1}]
TOL = 5e-4
Z31 = -0.5                                       # printed: P(Z ≤ −0.5) = 0.31


def solve(lo=8.86, hi=8.90):
    mean = (lo + hi) / 2
    return mean + 2 * (lo - mean) / Z31


def check(lo=8.86, hi=8.90):
    z = NormalDist().inv_cdf(0.31)
    sd = (hi - lo) / (-2 * z)
    return lo - z * sd + 2 * sd
