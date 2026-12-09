"""ข้อ 37 — จุดตัดของระนาบ 3x + 3y − z + 7 = 0 และ x = 3 − t, y = −1 + t, z = 4 − 3t: t = −3 at (6, −4, 13). ``check`` bisects the plane equation along the line."""

from ._meet import by_bisection, by_hand

PARAMS = {"point": (3.0, -1.0, 4.0), "direction": (-1.0, 1.0, -3.0), "normal": (3.0, 3.0, -1.0), "e": -7.0}
ANSWER = (6.0, -4.0, 13.0)
VARIANTS = [{"e": 0.0}, {"point": (0.0, 0.0, 0.0)}, {"normal": (1.0, 0.0, 0.0)}]
TOL = 1e-9


def solve(point=(3.0, -1.0, 4.0), direction=(-1.0, 1.0, -3.0), normal=(3.0, 3.0, -1.0), e=-7.0):
    return by_hand(point, direction, normal, e)


def check(point=(3.0, -1.0, 4.0), direction=(-1.0, 1.0, -3.0), normal=(3.0, 3.0, -1.0), e=-7.0):
    return by_bisection(point, direction, normal, e)
