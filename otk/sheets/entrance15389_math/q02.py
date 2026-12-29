"""ข้อ 2 — (1) "x > 0 gives P" is "x ≤ 0 or P"; (2) x + 1/x is never below 2.

``check`` tests many numbers."""
PARAMS = {'bound': 1}
ANSWER = '(1), (2)'
VARIANTS = [{'bound': 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(bound=1):
    return _label(True, bound < 2)


def check(bound=1):
    xs = [k / 8 for k in range(-80, 81)]
    said = [x > 0 and x + 1 / x > bound for x in xs]
    one = all((not x > 0 or s) == (x <= 0 or s) for x, s in zip(xs, said))
    return _label(one, all(s for x, s in zip(xs, said) if x > 0))
