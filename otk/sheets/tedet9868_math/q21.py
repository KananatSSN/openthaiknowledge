"""ข้อ 21 — The directions are 45°, −45°, 15°, −55° and 35°.

``check`` draws parallels through the corners; c is the angle at C."""
PARAMS = {'c': 145}
ANSWER = 90
VARIANTS = [{'c': 140}]


def solve(c=145):
    way = 180 - 135
    way -= 180 - 90
    way += 180 - 120
    way -= 180 - 110
    last = 180 - c
    return 180 - (last - way)


def check(c=145):
    # a parallel at every corner: slope before, inner angle and slope after make 180°
    slope = 180 - 135
    for inner in (90, 120, 110):
        slope = 180 - inner - slope
    return next(x for x in range(1, 180) if slope + x + (180 - c) == 180)

