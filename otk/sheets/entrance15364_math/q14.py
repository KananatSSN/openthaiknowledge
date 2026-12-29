"""ข้อ 14 — x + k√x rises when k = 1, so y = x only; with k = −1, √x + √y = 1 is allowed as well.

``check`` counts the y that go with several x."""
PARAMS = {'ks': (1, -1)}
ANSWER = 'ก'
VARIANTS = [{'ks': (-2, 1)}, {'ks': (1, 2)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(ks=(1, -1)):
    # (√x − √y)(√x + √y + k) = 0
    return _label(*(k >= 0 for k in ks))


def check(ks=(1, -1)):
    def one_y(k):
        roots = [i / 100 for i in range(1, 400)]            # √x and √y
        return all(sum(abs(s * s + k * s - t * t - k * t) < 1e-9 for t in roots) == 1 for s in roots[:60])
    return _label(*(one_y(k) for k in ks))
