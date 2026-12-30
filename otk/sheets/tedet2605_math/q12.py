"""ข้อ 12 — BC = k − 2 with the height (k − 2)/2: (k − 2)²/4 = 4.

``check`` finds k by bisection; m is the 2 times."""
PARAMS = {'m': 2}
ANSWER = 16
VARIANTS = [{'m': 3}]


def solve(m=2):
    return 4 * m * 2


def check(m=2):
    lo, hi = 2.0, 100.0
    for _ in range(200):
        k = (lo + hi) / 2
        x = (k - 2) / 2                      # where the lines meet
        if (k - 2) * x / 2 < m * 2 * 2 / 2:
            lo = k
        else:
            hi = k
    return round((lo - 2) ** 2, 9)

