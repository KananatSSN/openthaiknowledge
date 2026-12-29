"""ข้อ 3 — P, R(0.0111…) and S(π) are true; √2 is less than 2, so Q(√2) is false and the premise of 2 is false.

``check`` finds the four truth values from numbers."""
from math import pi, sqrt

PARAMS = {'c': 2}                               # y = √(x − c)
ANSWER = '2'
VARIANTS = [{'c': 1}]


def _list(p, q, r, s):
    def imp(a, b):
        return not a or b
    t = (imp(r, not s) and imp(not q, r), imp(not p or q, p != r), imp(not p or imp(q, p), q), imp(s or not imp(s, r), q))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def solve(c=2):
    return _list(True, c == 1, True, True)


def check(c=2):
    p = any(x * x != -1 for x in range(-3, 4))
    low = float('0.' + ''.join('0' * k + '1' for k in range(1, 8)))
    high = float('0.' + ''.join('0' * k + '1' for k in range(0, 8)))
    return _list(p, sqrt(2) - c >= 0, low < 1 / 90 < high, complex(pi).imag == 0)
