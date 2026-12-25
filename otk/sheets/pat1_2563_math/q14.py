"""ข้อ 14 — with u = (3/2)ˣ: u² + u − 2 = 0, u = 1, x = 0, so B = {1}.

The equation is 9ˣ + p·6ˣ − q·4ˣ = 0. The answer is the sum of 2ˣ over the roots. ``check`` scans the printed form."""
import math

PARAMS = {'p': 1, 'q': 2}
ANSWER = 1
VARIANTS = [{'q': 6}, {'p': -1, 'q': 0.75}, {'p': 3, 'q': 1}]


def solve(p, q):
    u = (-p + math.sqrt(p * p + 4 * q)) / 2              # the other root is negative
    return 2 ** (math.log(u) / math.log(1.5))


def check(p, q):
    g = lambda x: 9 ** x + p * 6 ** x - q * 4 ** x
    xs = [-10 + i / 50 + 0.0007 for i in range(1000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += 2 ** a
    return total
