"""ข้อ 29 — A: t = (3/5)ˣ has t + 1/t = 34/15, x = ±1. B: s = 5^(1/(2x)) has s² − 30s + 125 = 0, s = 5 or 25, x = ½ or ¼. Four numbers.

``k`` and ``c`` are the 34 and 125. ``check`` counts sign changes in the printed equations."""
import math

PARAMS = {'k': 34, 'c': 125}
ANSWER = 4
VARIANTS = [{'k': 50}, {'k': 20}, {'c': 29}]


def solve(k, c):
    A, B = set(), set()
    d = k * k - 900
    if d >= 0:
        A = {round(math.log((k + s * math.sqrt(d)) / 30, 0.6), 9) for s in (1, -1)}
    d = 225 - c
    if d >= 0:
        for s in (15 + math.sqrt(d), 15 - math.sqrt(d)):
            if s > 0 and s != 1:                          # 1/(2x) is never 0
                B.add(round(math.log(5) / (2 * math.log(s)), 9))
    return len(A | B)


def check(k, c):
    def roots(g, xs):
        out = []
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                out.append(a)
        return out
    A = roots(lambda x: 0.6 ** x - k / 15 + 0.6 ** -x, [-10.003 + j / 100 for j in range(2000)])
    h = lambda x: math.log(5 ** (1 / x) + c, 5) - math.log(6, 5) - 1 - 1 / (2 * x)
    B = roots(h, [0.0201 + j / 500 for j in range(5000)]) + roots(h, [-0.0201 - j / 500 for j in range(5000)])
    return len({round(x, 6) for x in A + B})
