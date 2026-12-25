"""ข้อ 34 — A: with t = (2/3)ˣ, 3t² − 5t + 2 = 0, x = 0 or 1. B: with u = x + √(1 − x²), u = u², so x = 0, 1 or −1/√2.
A ∪ B has 3 members.

The first equation is p·4ˣ + q·9ˣ = (p + q)·6ˣ. ``check`` scans both printed equations and tests the ends −1 and 1."""
import math

PARAMS = {'p': 3, 'q': 2}
ANSWER = 3
VARIANTS = [{'p': 2, 'q': 3}, {'p': 4, 'q': 1}, {'p': 9, 'q': 4}]


def solve(p, q):
    A = {0.0, round(math.log(q / p) / math.log(2 / 3), 9)}
    return len(A | {0.0, 1.0, round(-1 / math.sqrt(2), 9)})


def check(p, q):
    def roots(g, lo, hi):
        found = {float(e) for e in (lo, hi) if abs(g(e)) < 1e-12}
        n = 3000
        xs = [lo + (hi - lo) * (k + 0.37) / n for k in range(n)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                found.add(round(a, 7) + 0.0)
        return found
    first = roots(lambda x: math.log(p * 4 ** x + q * 9 ** x, 6) - x - math.log(p + q, 6), -10, 10)
    second = roots(lambda x: x + math.sqrt(1 - x * x) - 1 - 2 * x * math.sqrt(1 - x * x), -1, 1)
    return len(first | second)
