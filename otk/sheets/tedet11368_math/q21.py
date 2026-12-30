"""ข้อ 21 — 120, 300 and 660.

``check`` tries the amount; r is what is left."""
PARAMS = {'r': 30}
ANSWER = 660
VARIANTS = [{'r': 40}]


def solve(r=30):
    for _ in range(3):
        r = 2 * (r + 30)
    return r


def check(r=30):
    for start in range(8, 5000, 2):
        m = start
        for _ in range(3):
            m = m - m / 2 - 30
        if m == r:
            return start
    return None

