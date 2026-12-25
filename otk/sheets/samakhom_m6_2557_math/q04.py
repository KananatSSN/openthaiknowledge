"""ข้อ 4 — f rises all the way from −1 to 1 without reaching them. Both sentences are true.

``p`` = 1 is the power of x on top and ``h`` the 1 of (−1, 1). The answer is ((1), (2)). ``check`` samples f."""
import math

PARAMS = {'p': 1, 'h': 1}
ANSWER = (True, True)
VARIANTS = [{'h': 2}, {'p': 2}, {'p': 3}]


def solve(p, h):
    return p % 2 == 1, p == 1 and h == 1


def check(p, h):
    f = lambda x: x ** p / math.sqrt(x * x + 1)
    V = [f(k / 10) for k in range(-200, 201)]
    ends = f(-1e6), f(1e6)
    return all(a < b for a, b in zip(V, V[1:])), max(map(abs, V)) < h and abs(ends[0] + h) < 1e-9 and abs(ends[1] - h) < 1e-9
