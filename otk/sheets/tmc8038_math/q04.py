"""ข้อ 4 — 3x + 30 = 360 gives x = 110, so the largest angle is 125°.

``check`` tries the values of x; extra holds the numbers added to x."""
PARAMS = {'extra': (6, 9, 15)}
ANSWER = 125
VARIANTS = [{'extra': (6, 9, 30)}]


def solve(extra=(6, 9, 15)):
    return (360 - sum(extra)) / 3 + max(extra)


def check(extra=(6, 9, 15)):
    for x in range(1, 360):
        angles = [x + e for e in extra]
        if sum(angles) == 360:
            return sorted(angles)[-1]

