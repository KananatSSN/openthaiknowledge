"""ข้อ 15 — The mean is (35 + 85)/2 = 60 and σ = 15/0.6 = 25: 25/60 = 5/12; P(Z > 0.6) = 0.27; 60 − 1.6 · 25 = 20.

``check`` uses the normal curve itself; s shifts all the marks."""
from fractions import Fraction
from math import erf, sqrt

PARAMS = {'s': 0}
ANSWER = '(1) 5/12; (2) 0.27; (3) 20'
VARIANTS = [{'s': 10}]
TABLE = {-1.6: 0.05, -1.5: 0.07, -0.6: 0.27, -0.5: 0.31, 0.5: 0.69, 0.6: 0.73, 1.5: 0.93, 1.6: 0.95}


def solve(s=0):
    mean = Fraction(35 + 85 + 2 * s, 2)
    sd = (45 + s - mean) / Fraction(-3, 5)
    z = float((75 + s - mean) / sd)
    low = next(k for k, v in TABLE.items() if v == 0.05)
    return f'(1) {sd / mean}; (2) {1 - TABLE[z]:.2f}; (3) {float(mean) + low * float(sd):g}'


def check(s=0):
    def area(z):
        return (1 + erf(z / sqrt(2))) / 2
    hits = []
    for mean in range(1, 200):
        for sd in range(1, 100):
            if abs((45 + s - mean) / sd + 0.6) < 1e-12 and abs(area((35 + s - mean) / sd) + area((85 + s - mean) / sd) - 1) < 1e-12:
                hits.append((mean, sd))
    assert len(hits) == 1
    mean, sd = hits[0]
    mark = max(x for x in range(200) if round(area((x - mean) / sd), 2) <= 0.05 and (x - mean) % 5 == 0)
    return f'(1) {Fraction(sd, mean)}; (2) {1 - area((75 + s - mean) / sd):.2f}; (3) {mark}'
