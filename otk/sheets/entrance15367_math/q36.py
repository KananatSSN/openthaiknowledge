"""ข้อ 36 — ก 1100/13 = 84.62; ข 1200/11 = 109.09, a rise of 9.09, not 10.09.

``check`` multiplies back to the prices."""
PARAMS = {'rise': 10.09}
ANSWER = 'ก'
VARIANTS = [{'rise': 9.09}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(rise=10.09):
    return _label(round(1100 / 13, 2) == 84.62, round(1200 / 11 - 100, 2) == rise)


def check(rise=10.09):
    # to two places an index is within 0.005 of the true one
    return _label(abs(84.62 * 13 - 1100) <= 0.005 * 13, abs((100 + rise) * 11 - 1200) <= 0.005 * 11 + 1e-9)
