"""ข้อ 20 — 290° → 70° → 160° → 20°, which is 12:40. The answer is the option number.

``check`` works in minute marks; o lists the minutes after 12."""
PARAMS = {'o': [20, 35, 40, 50, 55]}
ANSWER = 3
VARIANTS = [{'o': [35, 40, 50, 55, 20]}]


def solve(o=[20, 35, 40, 50, 55]):
    a = 9 * 30 + 20
    a = -a % 360
    a = (a + 90) % 360
    a = (180 - a) % 360
    assert a // 30 == 0
    return o.index(2 * a) + 1


def check(o=[20, 35, 40, 50, 55]):
    # the hand moves 5 marks an hour: 9:40 is mark 48 1/3; N: 60 − x, R4: + 15, W: 30 − x
    thirds = 145
    thirds = 180 - thirds
    thirds += 45
    thirds = (90 - thirds) % 180
    return next(k for k, m in enumerate(o, 1) if 5 * m == 20 * thirds)

