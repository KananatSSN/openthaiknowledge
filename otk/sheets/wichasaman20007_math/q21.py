"""ข้อ 21 — 34% within μ ± aσ means area 0.17 from 0 to a: a = 0.44. Then 2a = 0.88 has area 0.31, and 2·0.31 = 62%.

Percent ``p`` inside ±aσ and the multiple ``mult``. ``solve`` uses only the printed table; ``check`` uses
statistics.NormalDist (agreeing to the table's rounding)."""
from statistics import NormalDist

TABLE = {0.215: 0.085, 0.34: 0.133, 0.44: 0.17, 0.68: 0.25, 0.88: 0.31, 0.99: 0.34}
PARAMS = {'p': 34, 'mult': 2}
ANSWER = 62
TOL = 0.01
VARIANTS = [{'p': 26.6}, {'mult': 2.25}, {'p': 62, 'mult': 1.125}]


def solve(p=34, mult=2):
    a = next((z for z, v in TABLE.items() if abs(2 * v * 100 - p) < 1e-9), None)
    if a is None:
        return None
    z = round(a * mult, 3)
    v = next((v for k, v in TABLE.items() if abs(k - z) < 1e-9), None)
    return None if v is None else round(200 * v, 6)


def check(p=34, mult=2):
    nd = NormalDist()
    a = nd.inv_cdf(0.5 + p / 200)
    return 100 * (nd.cdf(mult * a) - nd.cdf(-mult * a))
