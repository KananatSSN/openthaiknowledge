"""ข้อ 10 — 25 < x < 63 and x > 41 (x < −1 is outside): 42 to 62, 21 numbers.

``check`` tests whole numbers; r is the 21."""
PARAMS = {'r': 21}
ANSWER = 21
VARIANTS = [{'r': 30}]


def solve(r=21):
    return 62 - (20 + r)


def check(r=21):
    return sum((x - 25) * (x - 63) < 0 and abs(x - 20) > r for x in range(-500, 501))
