"""ข้อ 5 — The ellipse with half-axes 5 and 8 touches the circle of radius 5 only at (±5, 0): two points.

``check`` walks along the ellipse; r2 is the 25 of the circle."""
PARAMS = {'r2': 25}
ANSWER = 2
VARIANTS = [{'r2': 36}]


def solve(r2=25):
    # y²(1 − 25/64) = r2 − 25
    y2 = (r2 - 25) * 64 / 39
    return 0 if y2 < 0 or y2 > 64 else 2 if y2 in (0, 64) else 4


def check(r2=25):
    # x² + y² − r2 at y = 8k/n on the right half; x = 0 only at the ends
    n = 4096
    v = [25 * (1 - (k / n) ** 2) + 64 * (k / n) ** 2 - r2 for k in range(-n, n + 1)]
    return 2 * (sum(a == 0 for a in v[1:-1]) + sum(a * b < 0 for a, b in zip(v, v[1:]))) + (v[0] == 0) + (v[-1] == 0)
