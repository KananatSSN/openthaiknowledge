"""ข้อ 14 — with the height BC = 3 and ∠D = 60°, AB = 3√3 − √3 = 2√3 and the area is 7.5√3, so ก fails; AC runs (−2√3, 3) from C,
so cos∠ACD = 2√3/√21 = 2/√7: ข holds (option 2).

The answer is the option. CD is given squared. ``check`` uses coordinates."""

PARAMS = {'cd2': 27, 'bc': 3, 'd': 60.0, 'area': 6, 'cos2': (4, 7)}
ANSWER = 2
VARIANTS = [{'area': 7.5}, {'cos2': (3, 7)}, {'cd2': 48, 'area': 10.5, 'cos2': (4, 7)}]


def solve(cd2=27, bc=3, d=60.0, area=6, cos2=(4, 7)):
    import math
    cd = math.sqrt(cd2)
    ab = cd - bc / math.tan(math.radians(d))
    g1 = abs((ab + cd) / 2 * bc - area * math.sqrt(3)) < 1e-9
    g2 = abs(ab * ab / (ab * ab + bc * bc) - cos2[0] / cos2[1]) < 1e-9
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]


def check(cd2=27, bc=3, d=60.0, area=6, cos2=(4, 7)):
    import math
    cd = math.sqrt(cd2)
    D, C = (0.0, 0.0), (cd, 0.0)
    A = (bc / math.tan(math.radians(d)), float(bc))
    B = (cd, float(bc))
    P = [A, B, C, D]
    ar = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    u, w = (A[0] - C[0], A[1] - C[1]), (D[0] - C[0], D[1] - C[1])
    cs = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
    g1 = abs(ar - area * math.sqrt(3)) < 1e-9
    g2 = abs(cs * cs - cos2[0] / cos2[1]) < 1e-9
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]
