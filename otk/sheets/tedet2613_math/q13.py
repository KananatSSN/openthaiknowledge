"""ข้อ 13 — A rubber is 6 cm, the scissors 18 and the stick 30.

``check`` tries the lengths of the rubber; c is the length of the 4 cm clip."""
PARAMS = {'c': 4}
ANSWER = 48
VARIANTS = [{'c': 6}]


def solve(c=4):
    rubber = 3 * c // 2
    return 3 * rubber + 5 * rubber


def check(c=4):
    for r in range(1, 50):
        if 3 * r + 3 * c == 5 * r:
            return 8 * r
    return None

