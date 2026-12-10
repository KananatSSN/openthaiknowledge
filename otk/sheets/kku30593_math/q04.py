"""ข้อ 4 — Kaem is 2x − 2: (2x − 2)² = 4x² − 8x + 4.

The answer is the coefficients (x², x, 1). ``check`` expands by evaluating at three points."""

PARAMS = {'k': 2, 'less': 2}
ANSWER = (4, -8, 4)
VARIANTS = [{'less': 3}, {'k': 3}, {'k': 3, 'less': 1}]


def solve(k=2, less=2):
    return (k * k, -2 * k * less, less * less)


def check(k=2, less=2):
    v = [(k * t - less) ** 2 for t in (0, 1, -1)]
    c = v[0]
    a = (v[1] + v[2] - 2 * c) // 2
    return (a, v[1] - a - c, c)
