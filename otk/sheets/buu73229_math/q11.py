"""ข้อ 11 — f = (x² − 2x)/(x² − 1): แนวตั้ง x = ±1 (the numerator is −1 and 3 there), แนวนอน y = 1 (equal degrees), ไม่มีแนวเฉียง.

The answer is (vertical asymptotes, horizontal asymptote, slant slope or None) (``_rat``).
"""

from ._rat import features, features_numeric

PARAMS = {"p": -2.0}
ANSWER = ((-1.0, 1.0), 1.0, None)
VARIANTS = [{"p": 3.0}, {"p": 0.5}, {"p": -4.0}]
TOL = 1e-6


def solve(p=-2.0):
    return features(p)[:3]


def check(p=-2.0):
    return features_numeric(p)[:3]
