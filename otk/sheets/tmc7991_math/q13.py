"""ข้อ 13 — 92 = 42 + 51 + 68 − 30 − 28 − 36 + x gives x = 25.

``check`` tries every value and adds the regions of the diagram; none is the 8 %."""
PARAMS = {'none': 8}
ANSWER = 25
VARIANTS = [{'none': 5}]


def solve(none=8):
    return 100 - none - (42 + 51 + 68) + (30 + 28 + 36)


def check(none=8):
    good = []
    for x in range(0, 29):
        ab, bc, ac = 30 - x, 28 - x, 36 - x
        a, b, c = 42 - x - ab - ac, 51 - x - ab - bc, 68 - x - bc - ac
        if min(ab, bc, ac, a, b, c) >= 0 and a + b + c + ab + bc + ac + x + none == 100:
            good.append(x)
    assert len(good) == 1
    return good[0]
