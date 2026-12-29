"""ข้อ 4 — The terms are 2x∛(2x), 3x∛(2x) and −(−4x∛(2x)): together 9x(2x)^(1/3).

The numbers under the roots are 2k³; the answer is the factor of x(2x)^(1/3).
``check`` evaluates the roots at one x."""
import math

PARAMS = {'nums': (16, 54, -128)}
ANSWER = 9
VARIANTS = [{'nums': (54, 16, -250)}, {'nums': (128, 432, 54)}, {'nums': (-16, 54, 128)}]


def solve(nums=(16, 54, -128)):
    def factor(n):
        k = round((abs(n) / 2) ** (1 / 3))
        assert 2 * k ** 3 == abs(n)
        return k if n > 0 else -k
    a, b, c = nums
    return factor(a) + factor(b) - factor(c)


def check(nums=(16, 54, -128)):
    x = 1.7

    def cbrt(v):
        return math.copysign(math.exp(math.log(abs(v)) / 3), v)
    a, b, c = (cbrt(n * x ** 4) for n in nums)
    return (a + b - c) / (x * cbrt(2 * x))
