"""ข้อ 26 — Steps of 7 to the right, and 5 more in the lower row.

``check`` tries both steps; b is the 90."""
PARAMS = {'b': 90}
ANSWER = 76
VARIANTS = [{'b': 88}]


def solve(b=90):
    d = (92 - 64) // 4
    down = b - (92 - d)
    return 92 - 3 * d + down


def check(b=90):
    for d in range(1, 50):
        upper = [92 - d * k for k in range(5)]
        for e in range(1, 50):
            lower = [v + e for v in upper]
            if upper[4] == 64 and lower[1] == b:
                return lower[3]
    return None

