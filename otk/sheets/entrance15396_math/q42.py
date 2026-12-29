"""ข้อ 42 — All three: (180 − 110)/2 = 35. Of the 790 gardeners 790 − 290 = 500 grow mangosteen, 85 of them with something else.

``check`` searches for the number growing all three."""
PARAMS = {'without': 290}                       # gardeners without mangosteen
ANSWER = 415
VARIANTS = [{'without': 300}]


def solve(without=290):
    return 790 - without - (70 + 50 - 35)


def check(without=290):
    r = {800 - 10 - without - (70 - x) - (50 - x) - x for x in range(51) if (70 - x) + (60 - x) + (50 - x) + x == 110}
    return r.pop() if len(r) == 1 else None
