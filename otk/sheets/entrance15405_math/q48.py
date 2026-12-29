"""ข้อ 48 — 4! orders of the subjects and 4!·3!·2!·1! inside them.

``check`` counts step by step: a new subject may start only when the last one is used up."""
from math import factorial, prod

PARAMS = {'books': (4, 3, 2, 1)}
ANSWER = 6912
VARIANTS = [{'books': (3, 3, 2)}]


def solve(books=(4, 3, 2, 1)):
    return factorial(len(books)) * prod(factorial(b) for b in books)


def check(books=(4, 3, 2, 1)):
    def go(left, now):
        if not any(left):
            return 1
        if now is not None and left[now]:
            return left[now] * go(left[:now] + (left[now] - 1,) + left[now + 1:], now)
        return sum(n * go(left[:i] + (n - 1,) + left[i + 1:], i) for i, n in enumerate(left) if n)
    return go(tuple(books), None)
