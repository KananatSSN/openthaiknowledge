"""ข้อ 21 — (6 − 1.35) · 1.4 = 6.51.

``check`` works in centimetres; a is the 6."""
PARAMS = {'a': 6}
ANSWER = 6.51
TOL = 1e-09
VARIANTS = [{'a': 5}]


def solve(a=6):
    return (a - 1.35) * 1.4


def check(a=6):
    second = 100 * a - 135
    return (second + second * 2 / 5) / 100

