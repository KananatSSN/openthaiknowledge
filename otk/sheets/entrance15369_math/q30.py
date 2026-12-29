"""ข้อ 30 — the shares below are 81.5%, 84.13% and 83.33%.

``check`` puts all three on the z scale of a normal curve."""
from math import erf, sqrt

PARAMS = {'decile': 8.15, 'above': 50}
ANSWER = '2'
VARIANTS = [{'decile': 8.5}, {'above': 45}]
_O = (('ชาย', 'ศักดิ์', 'ศรี'), ('ศักดิ์', 'ศรี', 'ชาย'), ('ศรี', 'ศักดิ์', 'ชาย'), ('ศักดิ์', 'ชาย', 'ศรี'))


def _pick(v):
    order = tuple(sorted(v, key=v.get, reverse=True))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == order) or 'ไม่มี'


def solve(decile=8.15, above=50):
    return _pick({'ชาย': decile * 10, 'ศักดิ์': 84.13, 'ศรี': 100 - above / 3})


def check(decile=8.15, above=50):
    def z(share):
        lo, hi = -5.0, 5.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (1 + erf(m / sqrt(2))) / 2 < share else (lo, m)
        return lo
    return _pick({'ชาย': z(decile / 10), 'ศักดิ์': 1, 'ศรี': z((300 - above) / 300)})
