"""ข้อ 15 — P(Z < 1) = 0.8413, so (12 − 10)/σ = 1 and σ = 2; P(|Z| > 1) = 2(1 − 0.8413) = 0.3174.

``check`` finds σ from the normal curve; g is the distance from the mean in both parts."""
from math import erf, sqrt

PARAMS = {'g': 2}
ANSWER = '(1) 2; (2) 0.3174'
VARIANTS = [{'g': 3}]
TABLE = {0.8413: 0.7999, 1.0: 0.8413, 1.5: 0.9332, 2.0: 0.9772}


def solve(g=2):
    z = next(k for k, v in TABLE.items() if v == 0.8413)
    return f'(1) {g / z:g}; (2) {2 * (1 - TABLE[z]):.4f}'


def check(g=2):
    def area(z):
        return round((1 + erf(z / sqrt(2))) / 2, 4)
    hits = [k / 10 for k in range(1, 200) if area(g / (k / 10)) == 0.8413]
    assert len(hits) == 1
    sd = hits[0]
    return f'(1) {sd:g}; (2) {area(-g / sd) + 1 - area(g / sd):.4f}'
