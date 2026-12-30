"""ข้อ 19 — ACB = 2 · 28° and ABC = 60°.

``check`` uses the angles on the line m; d is the 28."""
PARAMS = {'d': 28}
ANSWER = 64
VARIANTS = [{'d': 30}]


def solve(d=28):
    return 180 - 60 - 2 * d


def check(d=28):
    # in the triangle ADC the angle at A is DAB + BAC, and ACD = d
    return (180 - d - d) - 60

