"""ข้อ 21 — ส่วนประกอบของ u ที่ตั้งฉากกับ v: u − proj_v u = ⟨20/9, −26/9, 7/9⟩. ข้อ 20's projection, subtracted."""

from . import q20

PARAMS = {"u": (0.0, -4.0, 3.0), "v": (-2.0, -1.0, 2.0)}
ANSWER = (20 / 9, -26 / 9, 7 / 9)
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"v": (0.0, 2.0, 5.0)}, {"u": (-2.0, 1.0, 4.0), "v": (1.0, -3.0, 2.0)}]
TOL = 1e-9


def solve(u=(0.0, -4.0, 3.0), v=(-2.0, -1.0, 2.0)):
    return tuple(a - b for a, b in zip(u, q20.solve(u, v)))


def check(u=(0.0, -4.0, 3.0), v=(-2.0, -1.0, 2.0)):
    return tuple(a - b for a, b in zip(u, q20.check(u, v)))
