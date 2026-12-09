"""ข้อ 19 — the square (side 4) stands as a diamond; the two upper edges are folded onto the vertical diagonal, along lines 22.5° from it
(the kite fold). Each flap is a right triangle with legs 4 and 4 tan 22.5° = 4(√2 − 1), so the shaded flaps cover
2 · 8(√2 − 1) = 16√2 − 16.

The answer is the shaded area. ``solve`` uses tan 22.5°; ``check`` folds in coordinates and measures the flaps by the shoelace formula."""

PARAMS = {'area': 16}
ANSWER = 16 * 2 ** 0.5 - 16
VARIANTS = [{'area': 4}, {'area': 9}, {'area': 25}]
TOL = 1e-9
NOTE = 'Steps read as: crease the vertical diagonal, fold both upper edges onto it; the shaded part is the two flaps.'


def solve(area=16):
    import math
    s = math.sqrt(area)
    return s * s * math.tan(math.pi / 8)


def check(area=16):
    import math
    s = math.sqrt(area)
    d = s / math.sqrt(2)
    T, L, B = (0.0, d), (-d, 0.0), (0.0, -d)
    u = (-math.sin(math.pi / 8), -math.cos(math.pi / 8))       # fold line from T, 22.5° left of the diagonal
    # meet the edge L→B
    e = (B[0] - L[0], B[1] - L[1])
    den = u[0] * e[1] - u[1] * e[0]
    t = ((L[0] - T[0]) * e[1] - (L[1] - T[1]) * e[0]) / den
    Q = (T[0] + t * u[0], T[1] + t * u[1])
    # reflect L across the fold line
    w = (L[0] - T[0], L[1] - T[1])
    k = w[0] * u[0] + w[1] * u[1]
    L2 = (T[0] + 2 * k * u[0] - w[0], T[1] + 2 * k * u[1] - w[1])
    assert abs(L2[0]) < 1e-9                         # the edge lands on the diagonal
    flap = abs(T[0] * (Q[1] - L2[1]) + Q[0] * (L2[1] - T[1]) + L2[0] * (T[1] - Q[1])) / 2
    return 2 * flap
