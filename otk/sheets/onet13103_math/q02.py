"""ข้อ 2 — 763250 − 145000 = 618250, not 628250; each child gets 123650. The answer is the option number.

``check`` works backwards from the share; g is the price of the gold."""
PARAMS = {'g': 145000}
ANSWER = 3
VARIANTS = [{'g': 135000}]


def solve(g=145000):
    rest = 763250 - g
    ok = (rest // 5 == 123650, True, rest == 628250, g > rest / 5)
    return ok.index(False) + 1


def check(g=145000):
    share = next(s for s in range(100000, 200000, 50) if 5 * s + g == 763250)
    ok = (share == 123650, 5 * share == 763250 - g, 5 * share == 628250, g > share)
    return next(k for k, w in enumerate(ok, 1) if not w)

