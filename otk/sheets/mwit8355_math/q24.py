"""ข้อ 24 — in taxi distance, d(P, (−3, −1)) + d(P, (3, 3)) is least (10) exactly on the rectangle −3 ≤ x ≤ 3, −1 ≤ y ≤ 3 (area 24).

The answer is (x_min, x_max, y_min, y_max). ``check`` finds the minimisers on a quarter-unit grid and takes their bounding box.
"""

PARAMS = {"P": (-3, -1), "Q": (3, 3)}
ANSWER = (-3.0, 3.0, -1.0, 3.0)
VARIANTS = [{"Q": (5, -2)}, {"P": (0, 0), "Q": (0, 4)}, {"P": (2, 2), "Q": (-1, 7)}]


def solve(P=(-3, -1), Q=(3, 3)):
    return (float(min(P[0], Q[0])), float(max(P[0], Q[0])), float(min(P[1], Q[1])), float(max(P[1], Q[1])))


def check(P=(-3, -1), Q=(3, 3)):
    pts = [(i / 4, j / 4) for i in range(-60, 61) for j in range(-60, 61)]

    def f(p):
        return abs(p[0] - P[0]) + abs(p[1] - P[1]) + abs(p[0] - Q[0]) + abs(p[1] - Q[1])
    best = min(f(p) for p in pts)
    win = [p for p in pts if f(p) == best]
    return (min(p[0] for p in win), max(p[0] for p in win), min(p[1] for p in win), max(p[1] for p in win))
