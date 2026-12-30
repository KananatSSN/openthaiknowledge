"""ข้อ 156 — 418 = 5c + 15m and 1166 = 15c + 55m give y = −8.8x + 110, so y(8) = 39.6.

``check`` minimises the sum of squares by steps; t is the time."""
PARAMS = {'t': 8}
ANSWER = 39.6
VARIANTS = [{'t': 6}]


def solve(t=8):
    xs, ys = (1, 2, 3, 4, 5), (98, 95, 86, 75, 64)
    n, sx, sy = 5, sum(xs), sum(ys)
    m = (n * sum(x * y for x, y in zip(xs, ys)) - sx * sy) / (n * sum(x * x for x in xs) - sx * sx)
    return round((sy - m * sx) / n + m * t, 9)


def check(t=8):
    data = list(zip((1, 2, 3, 4, 5), (98, 95, 86, 75, 64)))
    m = c = 0.0
    for _ in range(20000):
        m -= 0.01 * sum((m * x + c - y) * x for x, y in data)
        c -= 0.01 * sum(m * x + c - y for x, y in data)
    return round(m * t + c, 6)
