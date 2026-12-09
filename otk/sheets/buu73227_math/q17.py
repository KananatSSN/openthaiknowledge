"""ข้อ 17 — y = (x² + c)/(x² − k²) (c = 4, k = 1): จุดตัดแกน y: (0, −c/k²) = (0, −4).

The answer is the y-intercept (``_rat``).
"""

from ._rat import features, features_numeric

PARAMS = {"c": 4.0, "k": 1.0}
ANSWER = -4.0
VARIANTS = [{"c": 9.0}, {"k": 2.0}, {"c": -2.0, "k": 3.0}]
TOL = 1e-6


def solve(c=4.0, k=1.0):
    r = features(c, k)
    return r[0]


def check(c=4.0, k=1.0):
    r = features_numeric(c, k)
    return r[0]
