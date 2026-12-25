"""ข้อ 16 — with u = 2x/(1 + x²), (1 + u)/(1 − u) = ((1 + x)/(1 − x))², so f(u) = 2f(x) and the integral is 2A.

In general u = ((1 + x)ᵐ − (1 − x)ᵐ)/((1 + x)ᵐ + (1 − x)ᵐ), m = 2 as printed. The answer is the multiple of A.
``check`` integrates both functions numerically from 0 to 0.6."""
import math

PARAMS = {'m': 2}
ANSWER = 2
TOL = 1e-7
VARIANTS = [{'m': 3}, {'m': 4}, {'m': 1}]


def solve(m):
    x = 0.5                                              # f(u)/f(x) is the same at every x
    ratio = lambda t: (1 + t) / (1 - t)
    u = ((1 + x) ** m - (1 - x) ** m) / ((1 + x) ** m + (1 - x) ** m)
    return math.log(ratio(u)) / math.log(ratio(x))


def check(m):
    f = lambda x: math.log10((1 + x) / (1 - x))

    def inner(x):
        odd = sum(math.comb(m, j) * x ** j for j in range(1, m + 1, 2))
        even = sum(math.comb(m, j) * x ** j for j in range(0, m + 1, 2))
        return odd / even                                # 2x/(1 + x²) for m = 2

    def area(g, n=400):
        h = 0.6 / n
        return h / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * g(j * h) for j in range(n + 1))
    return area(lambda x: f(inner(x))) / area(f)
