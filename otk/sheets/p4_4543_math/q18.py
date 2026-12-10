"""ข้อ 18 — a square of side 6 cm has angles adding to 360°, area 36 cm², AD = CD, but perimeter 24 cm, not 36 (option 3).

Each option is (claim, value): angle sum, area, perimeter, or whether AD equals CD. The answer is the 1-based false claim. ``check`` builds the square's corners and measures it."""

PARAMS = {'side': 6, 'opts': [('angles', 360), ('area', 36), ('perimeter', 36), ('ad_eq_cd', True)]}
ANSWER = 3
VARIANTS = [{'side': 9}, {'opts': [('angles', 360), ('area', 30), ('perimeter', 24), ('ad_eq_cd', True)]}, {'side': 4, 'opts': [('angles', 360), ('area', 16), ('perimeter', 16), ('ad_eq_cd', False)]}]


def solve(side=6, opts=[('angles', 360), ('area', 36), ('perimeter', 36), ('ad_eq_cd', True)]):
    true = {"angles": 360, "area": side * side, "perimeter": 4 * side, "ad_eq_cd": True}
    bad = [i + 1 for i, (k, v) in enumerate(opts) if true[k] != v]
    return bad[0] if len(bad) == 1 else None


def check(side=6, opts=[('angles', 360), ('area', 36), ('perimeter', 36), ('ad_eq_cd', True)]):
    P = [(0, 0), (side, 0), (side, side), (0, side)]
    area = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) // 2
    per = sum(abs(P[i][0] - P[(i + 1) % 4][0]) + abs(P[i][1] - P[(i + 1) % 4][1]) for i in range(4))
    A, C, D = P[0], P[2], P[3]
    ad = abs(A[0] - D[0]) + abs(A[1] - D[1])
    cd = abs(C[0] - D[0]) + abs(C[1] - D[1])
    true = {"angles": 4 * 90, "area": area, "perimeter": per, "ad_eq_cd": ad == cd}
    bad = [i + 1 for i, (k, v) in enumerate(opts) if true[k] != v]
    return bad[0] if len(bad) == 1 else None
