"""ข้อ 20 — AB = GE and the right isosceles triangles put C at the middle of BE; ABEG = 2a² = 50 gives a = 5, so CEG = 12.5 (ข true).
With ∠BDE = 80°, BD rises at 50° and AC falls at 45°, so x = 85°, and likewise y = 85°: x + y = 170 (ก false). Option 3.

The answer is the option. The angles x and y are read from the figure as the transcript describes it. ``check`` builds the figure."""

from fractions import Fraction

PARAMS = {'bde': 80.0, 'area': 50}
ANSWER = 3
VARIANTS = [{'bde': 90.0}, {'area': 72}, {'bde': 100.0, 'area': 18}]
NOTE = 'Statement ข is read with the printed 12.5 m²; variants change the data so either statement can flip.'


def solve(bde=80.0, area=50):
    a = (Fraction(area, 2)) ** 0.5
    x = 180 - 45 - (180 - bde) / 2
    y = x
    s1 = abs(x + y - 180) < 1e-9
    s2 = abs(a * a / 2 - 12.5) < 1e-9
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]


def check(bde=80.0, area=50):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    def meet(P, d, Q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((Q[0] - P[0]) * e[1] - (Q[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])

    a = math.sqrt(area / 2)
    B, C, E = (0.0, 0.0), (a, 0.0), (2 * a, 0.0)
    A, G = (0.0, a), (2 * a, a)
    base = (180 - bde) / 2
    D = (a, a * math.tan(math.radians(base)))
    X = meet(A, (C[0] - A[0], C[1] - A[1]), B, (D[0] - B[0], D[1] - B[1]))
    Y = meet(C, (G[0] - C[0], G[1] - C[1]), D, (E[0] - D[0], E[1] - D[1]))
    x = ang(X, B, C)
    y = ang(Y, G, D)
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    s1 = abs(x + y - 180) < 1e-6
    s2 = abs(shoe([C, E, G]) - 12.5) < 1e-6
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]
