"""ข้อ 11 — P is 0 < x < 3 and Q is 3 < x < 9: they never hold together, so only P → ~Q is always true.

``check`` tests the four options on many x."""
from math import log

PARAMS = {'lo': -2, 'hi': -1}
ANSWER = '4'
VARIANTS = [{'lo': -1, 'hi': 0}, {'lo': -1, 'hi': 4}]


def solve(lo=-2, hi=-1):
    a, b = 3.0 ** -hi, 3.0 ** -lo       # Q is (a, b)
    true = [a <= 0 and b >= 3, a >= 0 and b <= 3, False, a >= 3 or b <= 0]
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t) or 'ไม่มี'


def check(lo=-2, hi=-1):
    true = [True] * 4
    for i in range(-500, 1500):
        x = i / 100 + 0.005
        P, Q = x * x - 3 * x < 0, x > 0 and lo < log(x) / log(1 / 3) < hi
        for j, t in enumerate((not P or Q, not Q or P, P or Q, not P or not Q)):
            true[j] &= t
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t) or 'ไม่มี'
