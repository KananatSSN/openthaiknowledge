"""ข้อ 18 — ก only (0, 1); ข 10ˣ is never negative.

``check`` evaluates at many points."""
PARAMS = {'shift': 0}                           # y = 10ˣ − shift
ANSWER = 'ก'
VARIANTS = [{'shift': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(shift=0):
    return _label(True, shift >= 1)


def check(shift=0):
    xs = [k / 10 for k in range(-100, 101)]
    pts = [(x, 10 ** x - shift) for x in xs]
    return _label(sum(x == 0 for x, _ in pts) == 1, all(y < 0 for x, y in pts if x < 0))
