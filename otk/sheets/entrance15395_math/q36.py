"""ข้อ 36 — Mode 3, median 4, mean 4.5: the long tail is on the right.

``check`` takes the direction from the third powers of the deviations."""
PARAMS = {'mirror': False}                      # every number x turned into 10 − x
ANSWER = '2'
VARIANTS = [{'mirror': True}]
_X = (5, 1, 3, 2, 5, 4, 2, 7, 8, 3, 2, 1, 9, 8, 3, 5, 6, 9, 4, 3)


def _list(right, mean, median, mode):
    t = (False, right and mode == 3, not right and median == 4, not right and mean + median + mode == 12)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'


def solve(mirror=False):
    m = (90 / 20, 4, 3)
    if mirror:
        m = tuple(10 - v for v in m)
    return _list(m[0] > m[1], *m)


def check(mirror=False):
    x = sorted(10 - v if mirror else v for v in _X)
    mean = sum(x) / 20
    return _list(sum((v - mean) ** 3 for v in x) > 0, mean, (x[9] + x[10]) / 2, max(set(x), key=x.count))
