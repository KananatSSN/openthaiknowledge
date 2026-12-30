"""ข้อ 20 — A = (2, 6) and D = (8, 6).

``check`` tries the squares; v is the 360."""
PARAMS = {'v': 360}
ANSWER = 14
VARIANTS = [{'v': 1215}]


def solve(v=360):
    return 7 * round((v / 45) ** (1 / 3))


def check(v=360):
    for i in range(1, 1000):
        b = i / 10
        side = 3 * b
        if abs(((b + side) ** 2 - b * b) * side - v) < 1e-6:
            return b + side + side
    return None

