"""ข้อ 9 — 15 and 9 hours in summer. The answer is the option number.

``check`` compares with half a day; o lists the hours of night of the options."""
PARAMS = {'o': [(12,), (9,), (11,), (14,), (12, 9)]}
ANSWER = 2
VARIANTS = [{'o': [(9,), (11,), (14,), (12, 9), (12,)]}]


def solve(o=[(12,), (9,), (11,), (14,), (12, 9)]):
    most = max(abs(24 - 2 * x) for t in o for x in t)
    good = [k for k, t in enumerate(o, 1) if all(abs(24 - 2 * x) == most for x in t)]
    assert len(good) == 1
    return good[0]


def check(o=[(12,), (9,), (11,), (14,), (12, 9)]):
    single = {t[0]: k for k, t in enumerate(o, 1) if len(t) == 1}
    return single[max(single, key=lambda x: max(x, 24 - x) - min(x, 24 - x))]

