"""ข้อ 5 — Three o'clock. The answer is the option number.

``check`` counts the hour marks; o lists the hours."""
PARAMS = {'o': [13, 15, 16, 18, 22]}
ANSWER = 2
VARIANTS = [{'o': [15, 16, 18, 22, 13]}]


def solve(o=[13, 15, 16, 18, 22]):
    good = [k for k, h in enumerate(o, 1) if min(30 * h % 360, -30 * h % 360) == 90]
    assert len(good) == 1
    return good[0]


def check(o=[13, 15, 16, 18, 22]):
    return next(k for k, h in enumerate(o, 1) if h % 12 in (3, 9))

