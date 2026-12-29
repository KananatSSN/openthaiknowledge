"""ข้อ 13 — the domain of r⁻¹ is the range of 1/|x|: every y > 0.

``check`` solves for x at many values of y."""
PARAMS = {'bars': True}
ANSWER = '3'
VARIANTS = [{'bars': False}]


def solve(bars=True):
    return '3' if bars else '2'


def check(bars=True):
    ys = [k / 4 for k in range(-20, 21)]
    got = {y for y in ys if y and any(1 / (abs(x) if bars else x) == y for x in (1 / y, -1 / y))}
    said = (set(ys), {y for y in ys if y}, {y for y in ys if y > 0}, {y for y in ys if y >= 0})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got)
