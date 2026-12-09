"""ข้อ 30 — จุดตัดของระนาบ 5x + y + z + 3 = 0 และ x = 3 + t, y = −1 − t, z = 4 + 3t: t = −3 at (0, 2, −5).
``check`` bisects the plane equation along the line (sut72901 ``_meet``).
"""

from otk.sheets.sut72901_math._meet import by_bisection, by_hand

PARAMS = {"point": (3.0, -1.0, 4.0), "direction": (1.0, -1.0, 3.0), "normal": (5.0, 1.0, 1.0), "e": -3.0}
ANSWER = (0.0, 2.0, -5.0)
VARIANTS = [{"e": 0.0}, {"point": (0.0, 0.0, 0.0)}, {"normal": (1.0, 0.0, 0.0)}]
TOL = 1e-9


def solve(point=(3.0, -1.0, 4.0), direction=(1.0, -1.0, 3.0), normal=(5.0, 1.0, 1.0), e=-3.0):
    return by_hand(point, direction, normal, e)


def check(point=(3.0, -1.0, 4.0), direction=(1.0, -1.0, 3.0), normal=(5.0, 1.0, 1.0), e=-3.0):
    return by_bisection(point, direction, normal, e)
