"""ข้อ 12 — 224 + 240 + 336 − 64 − 80 − 40 + 24 = 640, so 160 of the 800 like none.

``check`` adds the regions; every is the number who like all three."""
PARAMS = {'every': 24}
ANSWER = 160
VARIANTS = [{'every': 30}]


def solve(every=24):
    return 800 - (224 + 240 + 336 - 64 - 80 - 40 + every)


def check(every=24):
    mc, tm, tc = 64 - every, 80 - every, 40 - every
    t, m, c = 224 - every - tm - tc, 240 - every - tm - mc, 336 - every - mc - tc
    assert min(mc, tm, tc, t, m, c) >= 0
    return 800 - (every + mc + tm + tc + t + m + c)
