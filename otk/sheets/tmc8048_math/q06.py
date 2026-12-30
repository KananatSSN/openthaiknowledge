"""ข้อ 6 — (−1 − 2)/(2 − (−1)) = −1.

``check`` finds the slope m for which both points have the same y − mx; y is the −1 of the second point."""
PARAMS = {'y': -1}
ANSWER = -1
VARIANTS = [{'y': 5}]


def solve(y=-1):
    return (y - 2) // 3


def check(y=-1):
    m, = [m for m in range(-50, 51) if 2 - m * -1 == y - m * 2]
    return m
