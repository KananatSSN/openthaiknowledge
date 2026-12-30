"""ข้อ 5 — 3! orders of the schools and 3!, 4!, 5! inside: 3! · 3! · 4! · 5! = 103,680.

``check`` counts rows step by step with the pupils left; the sizes are the parameter."""
from math import factorial

PARAMS = {'sizes': (3, 4, 5)}
ANSWER = 103680
VARIANTS = [{'sizes': (2, 4, 6)}]


def solve(sizes=(3, 4, 5)):
    out = factorial(len(sizes))
    for n in sizes:
        out *= factorial(n)
    return out


def check(sizes=(3, 4, 5)):
    def rows(left, now):
        if not any(left):
            return 1
        total = 0
        for k, n in enumerate(left):
            # a new school may start only when the present one is finished
            if n and (now is None or k == now or left[now] == 0):
                total += n * rows(left[:k] + (n - 1,) + left[k + 1:], k)
        return total
    return rows(tuple(sizes), None)
