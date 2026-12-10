"""ข้อ 11 — figure n has n + 1 triangles, so 100 triangles is figure 99.

The answer is the figure number. ``check`` counts up."""

PARAMS = {'t': 100}
ANSWER = 99
VARIANTS = [{'t': 50}, {'t': 2}, {'t': 1000}]


def solve(t=100):
    return t - 1


def check(t=100):
    n = 1
    while n + 1 != t:
        n += 1
    return n
