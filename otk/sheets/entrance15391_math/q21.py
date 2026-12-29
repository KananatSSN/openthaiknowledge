"""ข้อ 21 — f(x) = x(1 − x) − x = −x², so f(f(x)) − f(x) = x² − x⁴, at most 1/4.

``check`` searches a fine grid."""
PARAMS = {'a': 1}                               # the corner entry is a − x
ANSWER = 0.25
VARIANTS = [{'a': 2}, {'a': 4}]
TOL = 1e-5


def solve(a=1):
    b = a - 1                                   # f = bx − x², and (b − 1)f − f² peaks at f = (b − 1)/2
    return (b - 1) ** 2 / 4


def check(a=1):
    def f(x):
        return x * (a - x) - (-1) * (-x)
    return max(f(f(x)) - f(x) for x in (k / 2000 for k in range(-12000, 12001)))
