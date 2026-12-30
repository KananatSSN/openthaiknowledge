"""ข้อ 5 — 1,800 − 160. The answer is the option number.

``check`` adds up the frame around the hole."""
PARAMS = {'o': [480, 840, 1250, 1640, 1800]}
ANSWER = 4
VARIANTS = [{'o': [840, 1250, 1640, 1800, 480]}]


def solve(o=[480, 840, 1250, 1640, 1800]):
    return o.index(15 * 12 * 10 - 4 * 4 * 10) + 1


def check(o=[480, 840, 1250, 1640, 1800]):
    floor = sum(not (5 <= x < 9 and 4 <= y < 8) for x in range(15) for y in range(12))
    return o.index(floor * 10) + 1

