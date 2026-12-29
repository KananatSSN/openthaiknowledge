"""ข้อ 54 — The difference of cubes is 3x² − 33x + 91; less 61 it is 3(x − 1)(x − 10).

61 is ``c``; the answer is (leading coefficient, smaller root, larger root). ``check`` scans for zeros."""
import math

PARAMS = {'c': 61}
ANSWER = (3, 1, 10)
VARIANTS = [{'c': 37}, {'c': 19}, {'c': 91}]


def solve(c=61):
    d = math.isqrt(33 * 33 - 12 * (91 - c))
    return (3, (33 - d) // 6, (33 + d) // 6)


def check(c=61):
    def f(x):
        return (x - 5) ** 3 - (x - 6) ** 3 - c

    zeros = [x for x in range(-50, 51) if f(x) == 0]
    return ((f(1) + f(-1) - 2 * f(0)) // 2, zeros[0], zeros[-1])
