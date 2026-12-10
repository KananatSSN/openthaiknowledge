"""ข้อ 1.12 — ☆ + □ = △ and △ + ☆ = ○ + □ give ☆ = 3□, △ = 4□, ○ = 6□; two triangles (8□) balance one circle and two squares.

The answer is (circles, squares). The scales are (left, right) counts of (○, △, □, ☆). ``solve`` substitutes; ``check`` solves the
weights with numpy (□ = 1) and searches counts."""

PARAMS = {'scales': (((1, 0, 0, 0), (0, 1, 2, 0)), ((0, 1, 0, 1), (1, 0, 1, 0)), ((0, 0, 1, 1), (0, 1, 0, 0))), 'tri': 2}
ANSWER = (1, 2)
VARIANTS = [{'tri': 3}, {'tri': 5}, {'tri': 4}]
NOTE = 'When several counts balance, the one with the most circles is recorded.'


def solve(scales=(((1, 0, 0, 0), (0, 1, 2, 0)), ((0, 1, 0, 1), (1, 0, 1, 0)), ((0, 0, 1, 1), (0, 1, 0, 0))), tri=2):
    # from the three scales: ☆ = △ − □ ; ○ = △ + 2□ ; △ + ☆ = ○ + □ -> 2△ − □ = △ + 3□ -> △ = 4□
    tri_w = 4
    circ_w = tri_w + 2
    total = tri * tri_w
    out = [(c, total - 6 * c) for c in range(1, total // circ_w + 1) if total - circ_w * c >= 1]
    return out[-1] if out else None


def check(scales=(((1, 0, 0, 0), (0, 1, 2, 0)), ((0, 1, 0, 1), (1, 0, 1, 0)), ((0, 0, 1, 1), (0, 1, 0, 0))), tri=2):
    import numpy as np
    M = np.array([[lhs[i] - rhs[i] for i in range(4)] for lhs, rhs in scales], dtype=float)
    M = np.vstack([M, [0, 0, 1, 0]])
    w = np.linalg.solve(M, [0, 0, 0, 1])                  # weights of ○, △, □, ☆ with □ = 1
    total = tri * w[1]
    out = [(c, s) for c in range(1, 50) for s in range(1, 50) if abs(c * w[0] + s * w[2] - total) < 1e-9]
    return max(out) if out else None
