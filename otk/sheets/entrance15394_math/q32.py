"""ข้อ 32 — det A = 1 − c²: 4(1 − c²)² + (1 − c²)² = 45 gives 1 − c² = −3, c = ±2.

``check`` puts ±√n into the printed equation."""
from math import sqrt

PARAMS = {'rhs': 45}
ANSWER = '4'
VARIANTS = [{'rhs': 80}]
_S = ((-3, -2, sqrt(5)), (2, 3, -sqrt(5)), (-sqrt(2), 2, 3), (sqrt(2), -2, 2))


def _pick(r):
    return ', '.join(str(i) for i, s in enumerate(_S, 1) if all(any(abs(x - y) < 1e-9 for y in s) for x in r)) or 'ไม่มี'


def solve(rhs=45):
    q = sqrt(rhs / 5)
    return _pick([s * sqrt(1 - d) for d in (q, -q) if d <= 1 for s in (1, -1)])


def check(rhs=45):
    r = []
    for c in [s * sqrt(n) for n in range(40) if n != 1 for s in (1, -1)]:
        a = (c * c - 1, 0, 0, c * c - 1)        # A² by hand: [[c, −1], [1, −c]]²
        d = c * -c + 1
        inv_t = (-c / d, -1 / d, 1 / d, c / d)
        if abs(4 * a[0] * a[3] + (1 - c * c) ** 3 * (inv_t[0] * inv_t[3] - inv_t[1] * inv_t[2]) - rhs) < 1e-6:
            r.append(c)
    return _pick(r)
