"""ข้อ 23 — AB = 3 and the angle at B is right, so BC = 6 and cot C = 6/3.

``check`` finds the angle at C from the coordinates."""
PARAMS = {'k': 12, 'area': 9}
ANSWER = 2
VARIANTS = [{'area': 18}, {'k': 8, 'area': 6}]


def solve(k=12, area=9):
    ab = k / 4
    return 2 * area / ab / ab


def check(k=12, area=9):
    # the directrix is x = −p where (p, 2p) is on the curve
    p = next(j / 8 for j in range(1, 400) if (2 * j / 8) ** 2 == k * j / 8)
    y = next(j / 8 for j in range(1, 4000) if abs(p * j / 8 / 2 - area) < 1e-9)
    u, v = (p, -y), (0, -y)                     # from C to A and to B
    dot, cross = u[0] * v[0] + u[1] * v[1], u[0] * v[1] - u[1] * v[0]
    return dot / abs(cross)
