"""ข้อ 10 — 28 and 18 boxes of 2 cm.

``check`` uses the ends of the lines; r is the radius in cm."""
PARAMS = {'r': 8}
ANSWER = 20
VARIANTS = [{'r': 12}]


def solve(r=8):
    box = r // 4
    ab, cd = (4 + 10 + 10 + 4) * box, (4 + 10 + 4) * box
    return ab - cd


def check(r=8):
    a, b, c, d = 2, 30, 7, 25
    return (b - a - (d - c)) * r / 4

