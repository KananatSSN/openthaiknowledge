"""ข้อ 22 — 67% above 117.8 means area 0.17 below the mean: z = −0.44. 9% above 126.7 means area 0.41: z = 1.34. So
8.9 = 1.78σ, σ = 5 and μ = 117.8 + 2.2 = 120. 125 is z = 1: 0.5 + 0.3413 = 84.13%.

The printed table's first column reads Z = 0.17 with area 0.4554 (that area belongs to Z = 1.7); the entry is not used.
The answer is in percent. ``solve`` uses the printed table; ``check`` uses statistics.NormalDist."""
from statistics import NormalDist

TABLE = {0.17: 0.4554, 0.44: 0.17, 1.0: 0.3413, 1.1: 0.3643, 1.2: 0.3849, 1.34: 0.41}
PARAMS = {'p1': 0.67, 'x1': 117.8, 'p2': 0.09, 'x2': 126.7, 'x': 125}
ANSWER = 84.13
TOL = 0.002
VARIANTS = [{'x': 125.5}, {'x': 126}, {'x': 117.8}]


def z_from_above(p):                         # P(Z > z) = p
    area = abs(0.5 - p)
    z = next((k for k, v in TABLE.items() if abs(v - area) < 1e-9), None)
    return None if z is None else (z if p < 0.5 else -z)


def solve(p1=0.67, x1=117.8, p2=0.09, x2=126.7, x=125):
    z1, z2 = z_from_above(p1), z_from_above(p2)
    if z1 is None or z2 is None:
        return None
    sigma = (x2 - x1) / (z2 - z1)
    mu = x1 - z1 * sigma
    z = round((x - mu) / sigma, 2)
    a = next((v for k, v in TABLE.items() if abs(k - abs(z)) < 1e-9), None)
    if a is None:
        return None
    return round(100 * (0.5 + a if z >= 0 else 0.5 - a), 2)


def check(p1=0.67, x1=117.8, p2=0.09, x2=126.7, x=125):
    nd = NormalDist()
    z1, z2 = nd.inv_cdf(1 - p1), nd.inv_cdf(1 - p2)
    sigma = (x2 - x1) / (z2 - z1)
    mu = x1 - z1 * sigma
    return 100 * NormalDist(mu, sigma).cdf(x)
