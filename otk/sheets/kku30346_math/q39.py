"""ข้อ 39 — legs 1.5 and 2 give hypotenuse 2.5; scaled to 10 is ×4, so the area is 16 times as large.

The answer is the area factor. ``check`` computes both areas."""

PARAMS = {'legs': (1.5, 2.0), 'hyp': 10.0}
ANSWER = 16.0
VARIANTS = [{'hyp': 5.0}, {'hyp': 25.0}, {'legs': (5.0, 12.0), 'hyp': 39.0}]
TOL = 1e-9


def solve(legs=(1.5, 2.0), hyp=10.0):
    k = hyp / (legs[0] ** 2 + legs[1] ** 2) ** 0.5
    return k * k


def check(legs=(1.5, 2.0), hyp=10.0):
    import math
    k = hyp / math.hypot(*legs)
    return (legs[0] * k) * (legs[1] * k) / 2 / (legs[0] * legs[1] / 2)
