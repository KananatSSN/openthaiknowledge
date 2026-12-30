"""ข้อ 26 — The edge is 5, so a = 15 and b = 20: 35.

``check`` measures the net cell by cell; v is the volume."""
PARAMS = {'v': 125}
ANSWER = 35
VARIANTS = [{'v': 64}]


def solve(v=125):
    return 7 * round(v ** (1 / 3))


def check(v=125):
    e = next(k for k in range(1, 50) if k ** 3 == v)
    net = {(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1)}
    return e * (max(r for r, _ in net) + 1) + e * (max(c for _, c in net) + 1)

