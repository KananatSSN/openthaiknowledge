"""ข้อ 17 — −4x² = −1 gives x² = ¼; det 2(I − A)Aᵗ = 8 · (1 − x)(−3)(1 + x) · (−1) = 24 · ¾.

``check`` multiplies the matrices out for both values of x."""
PARAMS = {'d': -1}
ANSWER = 18
VARIANTS = [{'d': -4}, {'d': -16}]


def solve(d=-1):
    return 8 * -3 * (1 + d / 4) * d


def check(d=-1):
    out = set()
    for x in ((-d / 4) ** 0.5, -(-d / 4) ** 0.5):
        A = ((x, 5, -1), (0, 4, -2), (0, 0, -x))
        B = [[2 * sum(((i == k) - A[i][k]) * A[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
        out.add(round(sum(B[0][j] * (B[1][(j + 1) % 3] * B[2][(j + 2) % 3] - B[1][(j + 2) % 3] * B[2][(j + 1) % 3])
                          for j in range(3)), 9))
    v, = out
    return v
