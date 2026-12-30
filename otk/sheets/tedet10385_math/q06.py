"""ข้อ 6 — a² = 36, b² = 40 and c² = 52.

``check`` puts the points on a grid; d is PD = 10."""
PARAMS = {'d': 10}
ANSWER = 24
VARIANTS = [{'d': 17}]


def solve(d=10):
    a = d * d - 64
    return a + (a + 4) - (a + 16)


def check(d=10):
    h = next(h for h in range(1, 100) if h * h + (2 + 2 + 4) ** 2 == d * d)
    P = complex(0, h)
    return round(abs(P) ** 2 + abs(P - 2) ** 2 - abs(P - 4) ** 2, 9)

