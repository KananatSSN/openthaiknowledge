"""ข้อ 3 — Keng is x + 2: (x + 2)² = x² + 4x + 4.

The answer is the coefficients (x², x, 1). ``check`` expands by evaluating at three points."""

PARAMS = {'older': 2}
ANSWER = (1, 4, 4)
VARIANTS = [{'older': 3}, {'older': 5}, {'older': -1}]


def solve(older=2):
    return (1, 2 * older, older * older)


def check(older=2):
    v = [(t + older) ** 2 for t in (0, 1, -1)]
    c = v[0]
    a = (v[1] + v[2] - 2 * c) // 2
    return (a, v[1] - a - c, c)
