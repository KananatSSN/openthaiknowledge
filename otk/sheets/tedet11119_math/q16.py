"""ข้อ 16 — Paris is five hours behind. The answer is the option number.

``check`` turns the clock back hour by hour; o lists day and time."""
PARAMS = {'o': [[7, 2315], [7, 2215], [7, 2115], [8, 1915], [8, 2015]]}
ANSWER = 3
VARIANTS = [{'o': [[7, 2215], [7, 2115], [8, 1915], [8, 2015], [7, 2315]]}]


def solve(o=[[7, 2315], [7, 2215], [7, 2115], [8, 1915], [8, 2015]]):
    t = (8 * 24 + 2) - (10 - 5)
    return o.index([t // 24, t % 24 * 100 + 15]) + 1


def check(o=[[7, 2315], [7, 2215], [7, 2115], [8, 1915], [8, 2015]]):
    day, h = 8, 2
    bangkok = 10
    while bangkok != 5:
        bangkok, h = bangkok - 1, h - 1
        if h < 0:
            day, h = day - 1, 23
    return next(k for k, x in enumerate(o, 1) if x == [day, 100 * h + 15])

