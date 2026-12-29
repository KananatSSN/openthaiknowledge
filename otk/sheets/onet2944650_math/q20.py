"""ข้อ 20 — m = −(−3 + 2) = 1 and n = −6.

``check`` solves the two equations for m and n."""
PARAMS = {'r': 2}
ANSWER = -5
VARIANTS = [{'r': 4}]


def solve(r=2):
    return -(-3 + r) + -3 * r


def check(r=2):
    # 9 − 3m + n = 0 and r² + rm + n = 0
    m = (9 - r * r) / (r + 3)
    return m + (3 * m - 9)
