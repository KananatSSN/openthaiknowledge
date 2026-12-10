"""ข้อ 1.34 — in 3 hours the boat sails 60 km west and ends due north of the island; the island lay S57°W, so its distance south is
60 tan 33° = 39 km, the closest approach.

The answer is the distance with tan 33° = 0.65. ``check`` places the island and minimises the distance along the course."""

from fractions import Fraction

PARAMS = {'speed': 20, 'hours': 3, 'tan': (65, 100)}
ANSWER = 39
VARIANTS = [{'speed': 30}, {'hours': 2}, {'tan': (6, 10)}]


def solve(speed=20, hours=3, tan=(65, 100)):
    v = speed * hours * Fraction(*tan)
    return int(v) if v.denominator == 1 else float(v)


def check(speed=20, hours=3, tan=(65, 100)):
    west = speed * hours
    south = west * tan[0] / tan[1]
    island = (-west, -south)
    best = min(((island[0] + speed * t / 100) ** 2 + island[1] ** 2) ** 0.5 for t in range(0, 100 * hours * 2))
    return int(round(best)) if abs(best - round(best)) < 1e-6 else round(best, 9)
