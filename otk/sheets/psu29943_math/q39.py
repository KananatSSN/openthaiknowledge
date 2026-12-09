"""ข้อ 39 — AB = 15, BC = 20, AC = 25, sin A = 4/5: area ADE = 0.4·AD·AE = 150/25 = 6, so AD·AE = 15. Of (1, 15), (3, 5), (5, 3),
(15, 1) only AD = 5, AE = 3 gives a line with m > 0 and c > 0: D = (10, 30), d = 30.

The answer is d. ``solve`` uses AD·AE; ``check`` tries all whole AD, AE and computes the area by the shoelace formula."""

from fractions import Fraction

PARAMS = {'A': (10, 35), 'B': (10, 20), 'C': (30, 20), 'k': 25}
ANSWER = 30
VARIANTS = [{'k': 15}, {'k': 50}, {'k': 75}]


def solve(A=(10, 35), B=(10, 20), C=(30, 20), k=25):
    import math
    ab, ac = A[1] - B[1], math.dist(A, C)
    sinA = (C[0] - B[0]) / ac
    target = Fraction(round((C[0] - B[0]) * ab), 2) / k
    prod = target * 2 / Fraction(sinA).limit_denominator(1000)
    out = []
    for ad in range(1, ab + 1):
        ae = prod / ad
        if ae.denominator == 1 and ae <= ac:
            D = (A[0], A[1] - ad)
            E = (A[0] + float(ae) * (C[0] - A[0]) / ac, A[1] + float(ae) * (C[1] - A[1]) / ac)
            if E[0] != D[0]:
                m = (E[1] - D[1]) / (E[0] - D[0])
                c = D[1] - m * D[0]
                if m > 1e-12 and c > 1e-12:
                    out.append(D[1])
    return out[0] if len(out) == 1 else (tuple(out) if out else None)


def check(A=(10, 35), B=(10, 20), C=(30, 20), k=25):
    import math
    ac = math.dist(A, C)
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    big = area(A, B, C)
    out = []
    for ad in range(1, int(A[1] - B[1]) + 1):
        for ae in range(1, int(ac) + 1):
            D = (A[0], A[1] - ad)
            E = (A[0] + ae * (C[0] - A[0]) / ac, A[1] + ae * (C[1] - A[1]) / ac)
            if abs(area(A, D, E) * k - big) < 1e-9 and E[0] != D[0]:
                m = (E[1] - D[1]) / (E[0] - D[0])
                if m > 1e-12 and D[1] - m * D[0] > 1e-12:
                    out.append(D[1])
    return out[0] if len(out) == 1 else (tuple(out) if out else None)
