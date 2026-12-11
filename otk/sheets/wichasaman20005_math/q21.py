"""ข้อ 21 — 33% below 40 means area 0.17 between the mean and 40: z = −0.44, so μ = 40 + 4.4 = 44.4. Then 50 and 60
are z = 0.56 and 1.56: 0.4406 − 0.2123 = 0.2283, i.e. 22.83%.

The answer is in percent. ``solve`` uses only the printed table; ``check`` uses the exact normal distribution
(statistics.NormalDist), so the two agree to the table's rounding."""
from statistics import NormalDist

TABLE = {0.44: 0.17, 0.56: 0.2123, 1.44: 0.4251, 1.56: 0.4406, 1.7: 0.4554, 2.44: 0.4927}
PARAMS = {'sigma': 10, 'x0': 40, 'p0': 0.33, 'lo': 50, 'hi': 60}
ANSWER = 22.83
TOL = 0.05
VARIANTS = [{'lo': 40, 'hi': 60}, {'lo': 30, 'hi': 50}, {'lo': 50, 'hi': 61.4}]


def area(z):                      # area between 0 and z, signed
    z = round(z, 2)
    if z == 0:
        return 0.0
    key = next((k for k in TABLE if abs(k - abs(z)) < 1e-9), None)
    if key is None:
        return None
    return TABLE[key] if z > 0 else -TABLE[key]


def solve(sigma=10, x0=40, p0=0.33, lo=50, hi=60):
    target = 0.5 - p0
    z0 = next((k for k, v in TABLE.items() if abs(v - abs(target)) < 1e-9), None)
    if z0 is None:
        return None
    mu = x0 + z0 * sigma if p0 < 0.5 else x0 - z0 * sigma
    a, b = area((lo - mu) / sigma), area((hi - mu) / sigma)
    if a is None or b is None:
        return None
    return round(100 * (b - a), 2)


def check(sigma=10, x0=40, p0=0.33, lo=50, hi=60):
    z0 = NormalDist().inv_cdf(p0)
    d = NormalDist(x0 - z0 * sigma, sigma)
    return 100 * (d.cdf(hi) - d.cdf(lo))
