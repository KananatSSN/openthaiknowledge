"""ข้อ 28 — in a trapezoid with diagonals meeting at O: ABC = ABD, ACD = BCD and AOC = BOD: 3 pairs.

The answer is the number of equal-area pairs among the triangles drawn. ``check`` measures every triangle of a generic trapezoid."""

PARAMS = {'top': 4, 'bottom': 9}
ANSWER = 3
VARIANTS = [{'top': 3}, {'bottom': 12}, {'top': 5, 'bottom': 7}]
NOTE = 'Diagonals are AD and BC (A, B on the long base), as the transcript describes; the eight triangles drawn are counted.'


def solve(top=4, bottom=9):
    # sharing a base between parallels gives two pairs; subtracting the common triangle AOB (or COD) gives the third
    return 3 if top != bottom else 6


def check(top=4, bottom=9):
    from itertools import combinations
    A, B = (0.0, 0.0), (float(bottom), 0.0)
    C, D = (2.0, 5.0), (2.0 + top, 5.0)
    den = (D[0] - A[0]) * (C[1] - B[1]) - (D[1] - A[1]) * (C[0] - B[0])
    t = ((B[0] - A[0]) * (C[1] - B[1]) - (B[1] - A[1]) * (C[0] - B[0])) / den
    Op = (A[0] + t * (D[0] - A[0]), A[1] + t * (D[1] - A[1]))
    pts = {"A": A, "B": B, "C": C, "D": D, "O": Op}
    tris = ["AOB", "COD", "AOC", "BOD", "ABC", "ABD", "ACD", "BCD"]
    area = lambda s: abs((pts[s[1]][0] - pts[s[0]][0]) * (pts[s[2]][1] - pts[s[0]][1]) - (pts[s[2]][0] - pts[s[0]][0]) * (pts[s[1]][1] - pts[s[0]][1])) / 2
    return sum(1 for a, b in combinations(tris, 2) if abs(area(a) - area(b)) < 1e-9)
