"""ข้อ 10 — (x + 1)² + 16 = (x − 3)² gives 8x = −8, so the point is (−1, 0). The answer is x.

``check`` tests a net of points of the X axis; d is the number of the line x = d."""
PARAMS = {'d': 3}
ANSWER = (-1,)
VARIANTS = [{'d': 7}]


def solve(d=3):
    # 2x + 17 = −2dx + d²
    return ((d * d - 17) / (2 + 2 * d),)


def check(d=3):
    return tuple(k / 8 for k in range(-400, 401) if (k / 8 + 1) ** 2 + 16 == (k / 8 - d) ** 2)
