"""ข้อ 45 — The ratio test gives |x| < 1; at −1 the series alternates and converges, at 1 it diverges: [−1, 1).

The printed key closes the interval at 1. ``check`` compares long partial sums; the terms are (x/r)ⁿ/(2n − 1)."""
PARAMS = {'r': 1}
ANSWER = '[−1, 1)'
VARIANTS = [{'r': 2}]


def solve(r=1):
    return f'[−{r}, {r})'


def check(r=1):
    def settles(q):
        return abs(sum(q ** n / (2 * n - 1) for n in range(2001, 4001))) < 1e-3
    assert settles(0.99) and settles(-0.99) and not settles(1.01) and not settles(-1.01)
    left, right = settles(-1.0), settles(1.0)
    return ('[' if left else '(') + f'−{r}, {r}' + (']' if right else ')')
