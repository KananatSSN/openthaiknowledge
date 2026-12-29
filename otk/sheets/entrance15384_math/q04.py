"""ข้อ 4 — ก f jumps from 0 to 1; ข g is |x|, which has no break.

``check`` compares the sides with the value at 0."""
PARAMS = {'up': 1}                              # f(x) = up for x ≥ 0
ANSWER = 'ก'
VARIANTS = [{'up': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(up=1):
    return _label(up != 0, False)


def check(up=1):
    def broken(h):
        return max(abs(h(1e-9) - h(0)), abs(h(-1e-9) - h(0))) > 1e-6
    return _label(broken(lambda x: -x if x < 0 else up), broken(lambda x: -x if x < 0 else x))
