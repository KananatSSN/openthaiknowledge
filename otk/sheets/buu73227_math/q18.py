"""ข้อ 18 — y = (x² + c)/(x² − k²) (c = 4, k = 1): เส้นกำกับ: แนวตั้ง x = ±1, แนวนอน y = 1, ไม่มีแนวเฉียง.

The answer is (vertical asymptotes, horizontal asymptote, slant slope or None) (``_rat``).
"""

from ._rat import features, features_numeric

PARAMS = {"c": 4.0, "k": 1.0}
ANSWER = ((-1.0, 1.0), 1.0, None)
VARIANTS = [{"c": 9.0}, {"k": 2.0}, {"c": -2.0, "k": 3.0}]
TOL = 1e-6


def solve(c=4.0, k=1.0):
    r = features(c, k)
    return r[1:]


def check(c=4.0, k=1.0):
    r = features_numeric(c, k)
    return r[1:]
