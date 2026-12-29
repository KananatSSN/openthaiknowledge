"""ข้อ 1 — A is x > 1/2 and B is (−3, −1) ∪ [5, ∞), so A − B = (1/2, 5).

``check`` tests fine steps of x in both sets."""
PARAMS = {'c': 1, 'top': 5}
ANSWER = 5.5
VARIANTS = [{'top': 7}, {'c': 4}]


def solve(c=1, top=5):
    return c / 2 + top


def check(c=1, top=5):
    xs = [i / 4 + 0.125 for i in range(-80, 80)]
    out = [x for x in xs if x > abs(x - c) and not (x - top) / ((x + 1) * (x + 3)) >= 0]
    return out[0] - 0.125 + out[-1] + 0.125
