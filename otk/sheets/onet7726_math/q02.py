"""ข้อ 2 — 6 · 142250 = 853500 = 8.535 · 10⁵. The answer is the pair (8.535, 5).

``check`` adds the whales and moves the point; w is the 142250."""
PARAMS = {'w': 142250}
ANSWER = (8.535, 5)
TOL = 1e-09
VARIANTS = [{'w': 182250}]


def solve(w=142250):
    v = 6 * w
    e = len(str(v)) - 1
    return (v / 10 ** e, e)


def check(w=142250):
    v, e = sum([w] * 6), 0
    while v >= 10:
        v, e = v / 10, e + 1
    return (round(v, 9), e)

