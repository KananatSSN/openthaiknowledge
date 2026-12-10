"""ข้อ 24 — PQ = 66 − 25 = 41, so PQRS is 1,025 cm²; triangle STR is half of it (512.5), so STU = 512.5 − 220 = 292.5, which is
28.54%.

The answer is the percentage to 2 decimal places. ``check`` places T and U in coordinates (U found by bisection) and uses the shoelace
formula."""

from fractions import Fraction

PARAMS = {'perim': 132, 'ps': 25, 'sur': 220}
ANSWER = 28.54
VARIANTS = [{'sur': 300}, {'ps': 30}, {'perim': 100, 'ps': 20, 'sur': 100}]
TOL = 1e-9


def solve(perim=132, ps=25, sur=220):
    pq = Fraction(perim, 2) - ps
    rect = pq * ps
    v = (rect / 2 - sur) * 100 / rect
    return float(int(v * 100 + Fraction(1, 2))) / 100


def check(perim=132, ps=25, sur=220):
    pq = perim / 2 - ps
    S, R, T = (0.0, 0.0), (pq, 0.0), (pq * 0.37, float(ps))
    area = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    lo, hi = 0.0, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        U = (T[0] + m * (R[0] - T[0]), T[1] + m * (R[1] - T[1]))
        if area([S, U, R]) > sur:
            lo = m
        else:
            hi = m
    U = (T[0] + lo * (R[0] - T[0]), T[1] + lo * (R[1] - T[1]))
    return round(area([S, T, U]) / (pq * ps) * 100, 2)
