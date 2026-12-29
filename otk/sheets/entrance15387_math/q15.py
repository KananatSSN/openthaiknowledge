"""ข้อ 15 — C₁₂ = b + c = 1 and det A = −2a − (b + c) = −5.

``check`` tries whole entries."""
PARAMS = {'c12': 1, 'det': -5}
ANSWER = 2
VARIANTS = [{'det': -7}, {'c12': 3}]


def solve(c12=1, det=-5):
    return (-det - c12) / 2


def check(c12=1, det=-5):
    out = set()
    for a in range(-9, 10):
        for b in range(-9, 10):
            for c in range(-9, 10):
                M = ((a, -1, 0), (b, 1, 1), (c, 1, -1))
                d = sum(M[0][j] * (M[1][(j + 1) % 3] * M[2][(j + 2) % 3] - M[1][(j + 2) % 3] * M[2][(j + 1) % 3]) for j in range(3))
                if -(b * -1 - 1 * c) == c12 and d == det:
                    out.add(a)
    v, = out
    return v
