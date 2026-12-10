"""ข้อ 7 — √192 − √432 + √75 = 8√3 − 12√3 + 5√3 = √3, so x + 7 = 3, x = −4 and ∛(2x) = ∛(−8) = −2.

The answer is ∛(2x). ``solve`` simplifies the surds by their square parts; ``check`` evaluates numerically.
"""

import math

PARAMS = {"terms": (192, -432, 75), "c": 7}
ANSWER = -2.0
VARIANTS = [{"c": 4}, {"terms": (12, 27, -48)}, {"terms": (50, -8, -18), "c": 6}]
TOL = 1e-9


def solve(terms=(192, -432, 75), c=7):
    coef = {}
    for t in terms:
        n, k, out = abs(t), 2, 1
        while k * k <= n:
            while n % (k * k) == 0:
                n, out = n // (k * k), out * k
            k += 1
        coef[n] = coef.get(n, 0) + (1 if t > 0 else -1) * out
    (rad, a), = [(r, a) for r, a in coef.items() if a] or [(1, 0)]
    x = a * a * rad - c
    return math.copysign(abs(2 * x) ** (1 / 3), x)


def check(terms=(192, -432, 75), c=7):
    s = sum(math.copysign(math.sqrt(abs(t)), t) for t in terms)
    x = s * s - c
    return math.copysign(abs(2 * x) ** (1 / 3), x)
