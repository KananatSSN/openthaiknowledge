"""ข้อ 38 — จุดตัดของระนาบ xz (y = 0) และ x = 3 + 2t, y = 3 + t, z = 1 + 2t: t = −3 at (−3, 0, −5). ``check`` bisects the plane equation along the line."""

from ._meet import by_bisection, by_hand

PARAMS = {"point": (3.0, 3.0, 1.0), "direction": (2.0, 1.0, 2.0), "normal": (0.0, 1.0, 0.0), "e": 0.0}
ANSWER = (-3.0, 0.0, -5.0)
VARIANTS = [{"e": 1.0}, {"point": (1.0, 5.0, 0.0)}, {"normal": (0.0, 0.0, 1.0)}]
TOL = 1e-9


def solve(point=(3.0, 3.0, 1.0), direction=(2.0, 1.0, 2.0), normal=(0.0, 1.0, 0.0), e=0.0):
    return by_hand(point, direction, normal, e)


def check(point=(3.0, 3.0, 1.0), direction=(2.0, 1.0, 2.0), normal=(0.0, 1.0, 0.0), e=0.0):
    return by_bisection(point, direction, normal, e)
