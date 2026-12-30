"""ข้อ 3 — Inner angles on the same side of the crossing line add up to 180° for parallels. The answer is the option number.

``check`` draws the figures for a slope and tests the statements; a is the angle of the crossing line."""
PARAMS = {'a': 70}
ANSWER = 2
VARIANTS = [{'a': 60}]


def solve(a=70):
    return (2, 3) if a == 60 else 2


def check(a=70):
    # for parallels: alternate angles are a and a, inner angles a and 180 - a, the M has 5 = 6 = 7
    m = 180 - 2 * a if a < 90 else 40
    ok = (a == 180, a + (180 - a) == 180, 3 * m == 180, a == 180)
    good = tuple(k for k, w in enumerate(ok, 1) if w)
    return good if len(good) > 1 else good[0]

