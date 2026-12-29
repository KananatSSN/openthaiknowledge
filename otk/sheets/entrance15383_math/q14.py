"""ข้อ 14 — y is 0 for x ≥ 0 and −2x for x < 0: every y ≥ 0.

``check`` solves for x at many values of y."""
PARAMS = {'sign': -1}                           # y = |x| + sign · x
ANSWER = '3'
VARIANTS = [{'sign': 0.5}, {'sign': 2}]


def solve(sign=-1):
    return '1' if abs(sign) > 1 else '3'


def check(sign=-1):
    ys = [k / 4 for k in range(-20, 21)]
    xs = [k / 24 for k in range(-600, 601)]
    values = [abs(x) + sign * x for x in xs]
    got = {y for y in ys if min(abs(v - y) for v in values) < 1e-9}
    said = (set(ys), {y for y in ys if y <= 0}, {y for y in ys if y >= 0}, {0})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got) or 'ไม่มี'
