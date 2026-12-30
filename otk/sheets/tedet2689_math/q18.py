"""ข้อ 18 — Five hour spaces of 30°.

``check`` moves the hands from twelve; h is the hour."""
PARAMS = {'h': 5}
ANSWER = 150
VARIANTS = [{'h': 8}]


def solve(h=5):
    return min(30 * h, 360 - 30 * h)


def check(h=5):
    half = h * 60 * 0.5
    other = 360 - half
    return half if half < other else other

