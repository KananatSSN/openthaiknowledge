"""ข้อ 26 — Area r(20 − 2r)/2 is greatest at r = 5: 25.

``check`` searches over the radius."""
PARAMS = {'P': 20}
ANSWER = 25
VARIANTS = [{'P': 24}]


def solve(P=20):
    return P * P / 16


def check(P=20):
    return max(r * (P - 2 * r) / 2 for r in (P * k / 4000 for k in range(2001)))
