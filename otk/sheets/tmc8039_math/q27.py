"""ข้อ 27 — Triangles EDF and FCB are similar with the ratio 30 : 40; with BC = w this gives w = 38.4 and DF = 28.8 cm = 288 mm.

``check`` finds F with coordinates; ab and ae are in centimetres."""
from math import sqrt

PARAMS = {'ab': 40, 'ae': 30}
ANSWER = 288
TOL = 1e-6
VARIANTS = [{'ab': 80, 'ae': 60}]


def solve(ab=40, ae=30):
    # A reflected in BE lies 2 · ab² · ae/(ab² + ae²) to the right of A and ab − … above B
    return 10 * 2 * ae * ae * ab / (ab * ab + ae * ae)


def check(ab=40, ae=30):
    lo, hi = float(ae), float(ab)
    for _ in range(200):                                    # w = AD, F on CD with BF = AB and EF = AE
        w = (lo + hi) / 2
        cf = sqrt(ab * ab - w * w)
        ef = sqrt((w - ae) ** 2 + (ab - cf) ** 2)
        lo, hi = (w, hi) if ef < ae else (lo, w)
    return 10 * (ab - sqrt(ab * ab - lo * lo))

