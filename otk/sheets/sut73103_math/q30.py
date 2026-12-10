"""ข้อ 30 — L{a e^{mx} − b sin(wx)} (a = 6, m = 5, b = 3, w = 4).

a/(s − m) − bw/(s² + w²) = (a s² − bw s + aw² + bwm)/((s − m)(s² + w²)) = 6(s² − 2s + 26)/(s³ − 5s² + 16s − 80).
The answer is ((a, −bw, aw² + bwm), (1, −m, w², −mw²)). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 6.0, "m": 5.0, "b": 3.0, "w": 4.0}
ANSWER = ((6.0, -12.0, 156.0), (1.0, -5.0, 16.0, -80.0))
VARIANTS = [{"a": 2.0}, {"m": 1.0}, {"b": -1.0, "w": 2.0}]
TOL = 1e-5


def solve(a=6.0, m=5.0, b=3.0, w=4.0):
    return ((a, -b * w, a * w * w + b * w * m), (1.0, -m, w * w, -m * w * w))


def check(a=6.0, m=5.0, b=3.0, w=4.0):
    values = [(s, laplace(lambda t: a * math.exp(m * t) - b * math.sin(w * t), s))
              for s in (m + 1.0 + 0.5 * j for j in range(7))]
    return rational_fit(values, 2, 3)
