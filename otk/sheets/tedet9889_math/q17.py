"""ข้อ 17 — The walls meet after 200/8 = 25 seconds: 25 · 20 = 500 m.

``check`` follows the particle from wall to wall; v is its speed."""
PARAMS = {'v': 20}
ANSWER = 500
VARIANTS = [{'v': 24}]


def solve(v=20):
    return v * 200 // 8


def check(v=20):
    a, b, x, way, right = 0.0, 200.0, 0.0, 0.0, True
    while b - a > 1e-10:
        t = (b - x) / (v + 5) if right else (x - a) / (v + 3)
        x += v * t if right else -v * t
        a, b, way, right = a + 3 * t, b - 5 * t, way + v * t, not right
    return round(way, 6)

