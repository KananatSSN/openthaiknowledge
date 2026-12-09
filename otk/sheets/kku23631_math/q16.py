"""ข้อ 16 — g = 2f − 4 < −12 means f < −4: for x < 1, 3x − 2 < −4 gives x < −2/3; for x ≥ 1, x − 5 < −4 gives x < 1, none. The largest
integer is m = −1, so |m| = 1.

The answer is |m|. ``check`` tries the integers."""

PARAMS = {'bound': -12}
ANSWER = 1
VARIANTS = [{'bound': -20}, {'bound': -30}, {'bound': -10}]


def solve(bound=-12):
    import math
    t = (bound + 4) / 2                          # need f(m) < t
    cands = [min(math.ceil((t + 2) / 3) - 1, 0)]  # 3m − 2 < t, m < 1
    if math.ceil(t + 5) - 1 >= 1:
        cands.append(math.ceil(t + 5) - 1)        # m − 5 < t, m ≥ 1
    return abs(max(cands))


def check(bound=-12):
    f = lambda x: 3 * x - 2 if x < 1 else x - 5
    return abs(max(m for m in range(-1000, 1000) if 2 * f(m) - 4 < bound))
