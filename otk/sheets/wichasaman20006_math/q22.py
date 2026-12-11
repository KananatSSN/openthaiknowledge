"""ข้อ 22 — 10% above 80 and 10% below 40: both are z = ±1.28 (area 0.4), so μ = 60 and σ = 40/2.56 = 15.625. Then
65 is z = 0.32 (area 0.1255): 0.5 − 0.1255 = 37.45%.

The answer is in percent. ``solve`` uses only the printed table; ``check`` uses statistics.NormalDist."""
from statistics import NormalDist

TABLE = {0.1: 0.0398, 0.32: 0.1255, 0.4: 0.1554, 1.0: 0.3413, 1.28: 0.4}
PARAMS = {'hi': 80, 'lo': 40, 'p': 0.1, 'x': 65}
ANSWER = 37.45
TOL = 0.05
VARIANTS = [{'x': 55}, {'x': 75.625}, {'x': 66.25}]


def solve(hi=80, lo=40, p=0.1, x=65):
    z0 = next((k for k, v in TABLE.items() if abs(v - (0.5 - p)) < 1e-9), None)
    if z0 is None:
        return None
    mu, sigma = (hi + lo) / 2, (hi - lo) / (2 * z0)
    z = round((x - mu) / sigma, 2)
    a = next((v for k, v in TABLE.items() if abs(k - abs(z)) < 1e-9), None)
    if a is None:
        return None
    return round(100 * (0.5 - a if z >= 0 else 0.5 + a), 2)


def check(hi=80, lo=40, p=0.1, x=65):
    z0 = NormalDist().inv_cdf(1 - p)
    d = NormalDist((hi + lo) / 2, (hi - lo) / (2 * z0))
    return 100 * (1 - d.cdf(x))
