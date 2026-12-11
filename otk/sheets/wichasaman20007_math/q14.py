"""ข้อ 14 — centre (3, 5), a² = 25 on the vertical, c = 4: foci (3, 9) and (3, 1). The farther from O is F₁ = (3, 9).
The line through (3, 9) and (0, 5) is 4x − 3y + 15 = 0, and its distance from F₂ = (3, 1) is |12 − 3 + 15|/5 = 24/5.

(x − h)²/A2 + (y − k)²/B2 = 1 and the line's other point P. ``check`` finds the nearest point of the line to F₂ by
ternary search."""
import math

PARAMS = {'h': 3, 'k': 5, 'A2': 9, 'B2': 25, 'P': (0, 5)}
ANSWER = 4.8
TOL = 1e-7
VARIANTS = [{'h': 2, 'k': 4, 'A2': 4, 'B2': 20, 'P': (0, 4)}, {'h': 1, 'k': 2, 'A2': 25, 'B2': 9, 'P': (0, 0)},
            {'h': -2, 'k': -1, 'P': (1, 1)}]


def foci(h, k, A2, B2):
    c = math.sqrt(abs(A2 - B2))
    pts = [(h, k + c), (h, k - c)] if B2 > A2 else [(h + c, k), (h - c, k)]
    pts.sort(key=lambda q: -math.hypot(*q))
    if abs(math.hypot(*pts[0]) - math.hypot(*pts[1])) < 1e-12:
        return None
    return pts


def solve(h=3, k=5, A2=9, B2=25, P=(0, 5)):
    fs = foci(h, k, A2, B2)
    if fs is None:
        return None
    (x1, y1), (x2, y2) = fs
    a, b = y1 - P[1], P[0] - x1                 # line a·x + b·y + c = 0 through F₁ and P
    c = -(a * x1 + b * y1)
    return abs(a * x2 + b * y2 + c) / math.hypot(a, b)


def check(h=3, k=5, A2=9, B2=25, P=(0, 5)):
    fs = foci(h, k, A2, B2)
    if fs is None:
        return None
    F1, F2 = fs
    # F₁ really is a focus: a point on the ellipse has distance sum 2·(major semi-axis)
    t = 0.7
    Q = (h + math.sqrt(A2) * math.cos(t), k + math.sqrt(B2) * math.sin(t))
    assert abs(math.dist(Q, F1) + math.dist(Q, F2) - 2 * math.sqrt(max(A2, B2))) < 1e-9
    pt = lambda s: (F1[0] + s * (P[0] - F1[0]), F1[1] + s * (P[1] - F1[1]))
    lo, hi = -1000.0, 1000.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, m2) if math.dist(pt(m1), F2) < math.dist(pt(m2), F2) else (m1, hi)
    return math.dist(pt((lo + hi) / 2), F2)
