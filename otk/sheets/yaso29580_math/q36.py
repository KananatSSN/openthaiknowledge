"""ข้อ 2.8 — AD = 12, so DC = 9 and BC = 14; the scale AC : PR = 15 : 30 gives x = PQ = 26 and y = QR = 28: 2x + y = 80.

The answer is 2x + y for AB, AC, BD and PR. ``check`` places the triangle in coordinates."""

PARAMS = {'ab': 13, 'ac': 15, 'bd': 5, 'pr': 30}
ANSWER = 80
VARIANTS = [{'pr': 45}, {'ab': 20, 'ac': 13, 'bd': 16}, {'ab': 10, 'ac': 17, 'bd': 6, 'pr': 34}]
TOL = 1e-6


def solve(ab=13, ac=15, bd=5, pr=30):
    import math
    ad = math.sqrt(ab * ab - bd * bd)
    bc = bd + math.sqrt(ac * ac - ad * ad)
    k = pr / ac
    v = 2 * ab * k + bc * k
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(ab=13, ac=15, bd=5, pr=30):
    import math
    # C on the x-axis at distance ac from A, with A above D and B left of D
    ad = math.sqrt(ab * ab - bd * bd)
    B, A = (0.0, 0.0), (float(bd), ad)
    lo, hi = bd, bd + 10 * ac
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.dist(A, (m, 0.0)) < ac else (lo, m)
    C = (lo, 0.0)
    k = pr / math.dist(A, C)
    v = 2 * k * math.dist(A, B) + k * math.dist(B, C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
