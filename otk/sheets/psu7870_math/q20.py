"""ข้อ 20 — the octagon's circumradius has R² = 2(2 + √2) for side 2; A₁A₂A₄A₇ cuts arcs of 45°, 90°, 135°, 90°, so its area is
½R²(sin 45° + sin 90° + sin 135° + sin 90°) = (2 + √2)² = 6 + 4√2.

The answer is the area. ``solve`` adds the central triangles; ``check`` walks the octagon's edges and uses the shoelace formula."""

PARAMS = {'n': 8, 's': 2.0, 'verts': (1, 2, 4, 7)}
ANSWER = 6 + 4 * 2 ** 0.5
VARIANTS = [{'verts': (1, 3, 5, 7)}, {'s': 1.0}, {'verts': (1, 2, 5, 6)}]
TOL = 1e-9


def solve(n=8, s=2.0, verts=(1, 2, 4, 7)):
    import math
    R = s / (2 * math.sin(math.pi / n))
    v = list(verts) + [verts[0] + n]
    return sum(0.5 * R * R * math.sin(2 * math.pi * (b - a) / n) for a, b in zip(v, v[1:]))


def check(n=8, s=2.0, verts=(1, 2, 4, 7)):
    import math
    P, x, y, h = [], 0.0, 0.0, 0.0
    for _ in range(n):
        P.append((x, y))
        x, y = x + s * math.cos(h), y + s * math.sin(h)
        h += 2 * math.pi / n
    Q = [P[i - 1] for i in verts]
    return abs(sum(Q[i][0] * Q[(i + 1) % len(Q)][1] - Q[(i + 1) % len(Q)][0] * Q[i][1] for i in range(len(Q)))) / 2
