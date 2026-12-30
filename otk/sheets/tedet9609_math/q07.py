"""ข้อ 7 — 55 and 45.

``check`` places the rays on a full turn; r is the 50° and t the 30°."""
PARAMS = {'r': 50, 't': 30}
ANSWER = 100
VARIANTS = [{'r': 40, 't': 30}]


def solve(r=50, t=30):
    return (105 - r) + (180 - 105 - t)


def check(r=50, t=30):
    # directions: N 0, Q 75, M 180, P 255
    q = 360 - 105 - 180
    first, second = t, q + r
    return (180 - second) + (q - first)

