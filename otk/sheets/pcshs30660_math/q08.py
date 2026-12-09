"""ข้อ 1.8 — the concrete is 0.1 m thick on four sides and the bottom: 10.8 × 20.8 × 2.5 = 561.6 m³.

The answer is the capacity. Sizes are in centimetres. ``check`` removes the concrete from the dug volume."""

PARAMS = {'w': 1100, 'ln': 2100, 'd': 260, 't': 10}
ANSWER = 561.6
VARIANTS = [{'t': 20}, {'d': 300}, {'w': 800, 'ln': 1500}]
TOL = 1e-9


def solve(w=1100, ln=2100, d=260, t=10):
    return (w - 2 * t) * (ln - 2 * t) * (d - t) / 10 ** 6


def check(w=1100, ln=2100, d=260, t=10):
    outer = w * ln * d
    walls = 2 * t * ln * (d - t) + 2 * t * (w - 2 * t) * (d - t)
    floor = w * ln * t
    return (outer - walls - floor) / 10 ** 6
