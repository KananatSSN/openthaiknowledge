"""ข้อ 62 — ∠ABC = 60°, ∠BAC = 50°, so y = 70; in BDEC, x = 360 − 60 − 80 − 70 = 150, and x − y = 80.

Given angles b = 120, d = 100, a = 130. ``check`` uses triangle ADE and the turning of rays."""

PARAMS = {'b': 120, 'd': 100, 'a': 130}
ANSWER = 80
VARIANTS = [{'b': 115}, {'d': 105}, {'a': 140, 'b': 110, 'd': 95}]


def solve(b=120, d=100, a=130):
    y = 180 - (180 - b) - (180 - a)
    x = 360 - (180 - b) - (180 - d) - y
    return x - y


def check(b=120, d=100, a=130):
    # directions of rays, with AB along 0°: AC turns 180 − a, BC makes b with AB produced
    ac, bc = 180 - a, b
    y = bc - ac
    ade = d                                      # vertically opposite the given angle
    aed = 180 - ade - ac
    return (180 - aed) - y
