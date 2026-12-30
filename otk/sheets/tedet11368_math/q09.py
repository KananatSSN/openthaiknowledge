"""ข้อ 9 — 340 are left.

``check`` eats piece by piece; e is the energy of a day."""
PARAMS = {'e': 1300}
ANSWER = 8
VARIANTS = [{'e': 1400}]


def solve(e=1300):
    return (e - 3 * 320) // 40


def check(e=1300):
    eaten, pieces = 320 + 320 + 320, 0
    while eaten + 40 <= e:
        eaten += 40
        pieces += 1
    return pieces

