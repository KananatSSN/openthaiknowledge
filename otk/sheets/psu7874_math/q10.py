"""ข้อ 10 — σ = 10 and σ/μ = 1/6 give μ = 60; 55 and 70 are z = −0.5 and 1: (0.5 − 0.3085) + 0.3413 = 53.28%.

The answer is the percentage, from the printed values. ``check`` works with areas to the left of z."""

PARAMS = {'cv': (1, 6), 'var': 100, 'lo': 55, 'hi': 70}
ANSWER = 53.28
VARIANTS = [{'hi': 60}, {'lo': 60}, {'cv': (1, 5), 'lo': 45, 'hi': 50}]
TOL = 1e-9


def solve(cv=(1, 6), var=100, lo=55, hi=70):
    import math
    sd = math.sqrt(var)
    mu = sd * cv[1] / cv[0]
    p01, pgt05 = 0.3413, 0.3085               # P(−1 < Z < 0), P(Z > 0.5)
    between0 = {0.0: 0.0, 0.5: 0.5 - pgt05, 1.0: p01}
    z1, z2 = (lo - mu) / sd, (hi - mu) / sd
    part = lambda z: math.copysign(between0[abs(z)], z)
    return round(100 * (part(z2) - part(z1)), 6)


def check(cv=(1, 6), var=100, lo=55, hi=70):
    import math
    sd = math.sqrt(var)
    mu = sd * cv[1] / cv[0]
    left = {-1.0: 0.5 - 0.3413, -0.5: 0.3085, 0.0: 0.5, 0.5: 1 - 0.3085, 1.0: 0.5 + 0.3413}
    return round(100 * (left[(hi - mu) / sd] - left[(lo - mu) / sd]), 6)
