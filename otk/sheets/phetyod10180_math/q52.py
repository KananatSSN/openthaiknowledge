"""ข้อ 52 — g′(x) = −x + x³/3! − … = −f(x), so the sum is 0.

``check`` adds the series at x = 1; the variant doubles f."""
from math import factorial, sin

PARAMS = {'s': 1}
ANSWER = 0
VARIANTS = [{'s': 2}]


def solve(s=1):
    return (s - 1) * sin(1)


def check(s=1):
    f = sum((-1) ** k / factorial(2 * k + 1) for k in range(12))
    dg = sum((-1) ** k * 2 * k / factorial(2 * k) for k in range(12))
    return dg + s * f
