"""ข้อ 5 — 3 + 8 + 4 + 4.

``check`` adds the corners from the angle sums; s lists the sides of the signs."""
PARAMS = {'s': (3, 8, 4, 4)}
ANSWER = 19
VARIANTS = [{'s': (3, 6, 4, 4)}]


def solve(s=(3, 8, 4, 4)):
    return sum(s)


def check(s=(3, 8, 4, 4)):
    angles = [180 * (n - 2) for n in s]
    return sum(angles) // 180 + 2 * len(s)

