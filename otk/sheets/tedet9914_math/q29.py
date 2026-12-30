"""ข้อ 29 — S = 1/(2√3) and T = 1 − 1/√3 in a quarter of area 1: T/S = 2√3 − 2.

``check`` uses coordinates; r is the value for √3."""
PARAMS = {'r': 1.73}
ANSWER = 146
VARIANTS = [{'r': 1.75}]


def solve(r=1.73):
    return round(200 * r - 200, 9)


def check(r=1.73):
    # the ray of 1 o'clock meets the top side at 1/r; tan 30 = 1/r
    S = 1 / r / 2
    T = 1 - 2 * S
    return round(100 * T / S, 6)

