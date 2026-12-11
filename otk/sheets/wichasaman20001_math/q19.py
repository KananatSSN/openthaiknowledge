"""ข้อ 19 — all four determinants are 0: in ก the rows differ by a constant row (3d, 3d, 3d), so R₁ − 2R₂ + R₃ = 0; in ข and ง
each row is a multiple of the one above (r³ or r⁶); in ค row₂ = 2^(3d) · row₁. The claimed values d, r, 2ᵈ, r² are all
positive, so no statement holds.

The answer is how many of ก–ง hold. ``check`` evaluates the four determinants numerically for the
given a₁, d, b₁, r."""

PARAMS = {'a1': 1, 'd': 2, 'b1': 1, 'r': 2}
ANSWER = 0
VARIANTS = [{'d': 1, 'r': 3}, {'a1': -4, 'd': 0.5, 'b1': 3, 'r': 0.5}, {'a1': 0, 'd': 3, 'b1': 2, 'r': 1.5}]


def solve(a1=1, d=2, b1=1, r=2):
    # every determinant is 0, and d > 0, r > 0 make every claimed value positive
    return sum(0 == v for v in (d, r, 2 ** d, r * r))


def _det(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def check(a1=1, d=2, b1=1, r=2):
    a = [a1 + i * d for i in range(9)]
    b = [b1 * r ** i for i in range(9)]
    grid = lambda s: [s[0:3], s[3:6], s[6:9]]
    vals = [_det(grid(a)), _det(grid(b)), _det(grid([2 ** x for x in a])), _det(grid([x * x for x in b]))]
    claims = [d, r, 2 ** d, r * r]
    return sum(1 for v, c in zip(vals, claims) if abs(v - c) < 1e-6 * max(1, abs(c)))
