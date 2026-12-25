"""ข้อ 10 — ก: the ellipse has centre (1, −2), a² = 5, c = 1, b² = 4: 4x² + 5y² − 8x + 20y + 4 = 0, not −12. ข: y′ = 2x = 2 at x = 1.
Only ข.

``F`` is the constant −12 and ``at`` the x of the point in ข. ``check`` finds points of the ellipse along rays and the nearest
point by a grid."""
import math

PARAMS = {'F': -12, 'at': 1}
ANSWER = 'ข'
VARIANTS = [{'F': 4}, {'at': 2}, {'F': 4, 'at': -1}]


def solve(F, at):
    return ('ก' if F == 4 else '') + ('ข' if 2 * at == 2 else '') or 'ไม่มี'


def check(F, at):
    first = True
    for k in range(12):
        dx, dy = math.cos(k * 0.5 + 0.1), math.sin(k * 0.5 + 0.1)
        lo, hi = 0.0, 10.0
        for _ in range(80):
            t = (lo + hi) / 2
            x, y = 1 + t * dx, -2 + t * dy
            short = math.dist((x, y), (0, -2)) + math.dist((x, y), (2, -2)) < 2 * math.sqrt(5)
            lo, hi = (t, hi) if short else (lo, t)
        first &= abs(4 * x * x + 5 * y * y - 8 * x + 20 * y + F) < 1e-9
    gap = lambda x: abs(2 * x - x * x - 4) / math.sqrt(5)
    best = min((k / 100 for k in range(-500, 501)), key=gap)
    return ('ก' if first else '') + ('ข' if abs(best - at) < 1e-9 else '') or 'ไม่มี'
