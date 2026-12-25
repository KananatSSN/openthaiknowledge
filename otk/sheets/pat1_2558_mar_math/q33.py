"""ข้อ 33 — with p = 3x + 4, q = 2x + 1 and t = log_p q: 2t + 1 + 1/t = 4, t = 1 or ½. p = q gives x = −3, not allowed; q² = p gives
4x² + x − 3 = 0, x = ¾ (x = −1 is not allowed). B = {4.5}.

3x + 4 is ux + v, and the second logarithm is of (ux + v)(2x + 1). ``check`` scans the printed equation."""
import math

PARAMS = {'u': 3, 'v': 4}
ANSWER = 4.5
TOL = 1e-6
VARIANTS = [{'u': 5}, {'u': 1}, {'u': 4, 'v': 10}]


def solve(u, v):
    d = math.sqrt((4 - u) ** 2 - 16 * (1 - v))
    roots = {(u - 4 + d) / 8, (u - 4 - d) / 8} | ({(v - 1) / (2 - u)} if u != 2 else set())
    good = [x for x in roots if 2 * x + 1 > 0 and abs(x) > 1e-12 and u * x + v > 0 and abs(u * x + v - 1) > 1e-12]
    return sum(8 * x * x for x in good)


def check(u, v):
    def g(x):
        m, n = math.sqrt(u * x + v), 2 * x + 1
        inside = 2 * u * x * x + (u + 2 * v) * x + v
        return math.log(math.sqrt(4 * x * x + 4 * x + 1)) / math.log(m) + math.log(inside) / math.log(n) - 4
    xs = [-0.4993 + k / 200 for k in range(4000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(30):
                m = (a + b) / 2
                if g(m) == 0:
                    a = m
                    break
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            if abs(g(a)) < 1e-6:                         # a jump past n = 1 is not a root
                total += 8 * a * a
    return total
