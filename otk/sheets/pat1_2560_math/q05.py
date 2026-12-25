"""ข้อ 5 — a = 2 cos 35° cos 15° and b = 2 cos 35° sin 15°, so ab = 2 cos² 35° sin 30° = cos² 35°: choice 3.

The angles are p and q in degrees; 35° is their mean m and 15° half their difference d. The answer lists the true
choices, with 20° read as q, 35° as m and 70° as 2m. ``check`` evaluates the choices as printed."""
import math

PARAMS = {'p': 50, 'q': 20}
ANSWER = (3,)
VARIANTS = [{'p': 80, 'q': 50}, {'p': 60, 'q': 30}, {'p': 70, 'q': 20}]


def solve(p, q):
    m, d = math.radians((p + q) / 2), math.radians((p - q) / 2)
    c2, s = math.cos(m) ** 2, math.sin(2 * d)            # a² + b² = 4c², ab = 2c² sin 2d
    gaps = (math.sin(m - d) - 2 * c2, 1 - 2 * c2, 1 - 2 * s, math.tan(m) ** 2 - 1 / (2 * s), 2 - 4 * (1 + s))
    return tuple(i for i, g in enumerate(gaps, 1) if abs(g) < 1e-9)


def check(p, q):
    r = math.radians
    a, b = math.cos(r(p)) + math.cos(r(q)), math.sin(r(p)) - math.sin(r(q))
    m = (p + q) / 2
    pairs = ((math.sin(r(q)), (a * a + b * b) / 2), (math.sin(r(m)) ** 2, (a * a + b * b) / 4),
             (math.cos(r(m)) ** 2, a * b), (math.tan(r(m)) ** 2, (a * a + b * b) / (4 * a * b)),
             (math.cos(r(2 * m)), (a + b) ** 2 - 1))
    return tuple(i for i, (x, y) in enumerate(pairs, 1) if abs(x - y) < 1e-9)
