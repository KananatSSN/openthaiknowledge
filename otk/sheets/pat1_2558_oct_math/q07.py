"""ข้อ 7 — A = 30°. sin² t = (1 − cos 2t)/2 gives 3/2 − ½[cos 2B + cos(60° + 2B) + cos(300° + 2B)] = 3/2 − cos 2B.

5 is ``n``. The answer is (constant, coefficient of cos 2B, coefficient of sin 2B). ``check`` reads them off the values at
B = 0°, 45° and 90°."""
import math

PARAMS = {'n': 5}
ANSWER = (1.5, -1, 0)
VARIANTS = [{'n': 3}, {'n': 2}, {'n': 4}]


def solve(n):
    a, b = math.pi / 3, n * math.pi / 3
    return 1.5, -(1 + math.cos(a) + math.cos(b)) / 2, (math.sin(a) + math.sin(b)) / 2


def check(n):
    A = math.asin(math.cos(math.pi / 3))
    f = lambda B: math.sin(B) ** 2 + math.sin(A + B) ** 2 + math.sin(n * A + B) ** 2
    zero, half, right = f(0), f(math.pi / 4), f(math.pi / 2)
    mid = (zero + right) / 2
    return mid, zero - mid, half - mid
