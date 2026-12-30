"""ข้อ 7 — Four edges of 9 and four of 8.

``check`` adds the faces and halves the sum; s is the side edge."""
PARAMS = {'s': 9}
ANSWER = 68
VARIANTS = [{'s': 10}]


def solve(s=9):
    return 4 * s + 4 * 8


def check(s=9):
    faces = [4 * 8] + [s + s + 8] * 4
    return sum(faces) // 2

