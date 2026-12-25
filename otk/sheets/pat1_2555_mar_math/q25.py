"""ข้อ 25 — a = 2 + √3 ≈ 3.73, b = 2 (b² = 2b) and c ≈ 3.15, so 1/b > 1/c > 1/a.

``a2`` is the (rational, √3) pair 7 + 4√3, ``k`` the 2 in the nest and ``c2`` the two numbers under the roots of c. The answer is the
order of 1/a, 1/b, 1/c from large to small. ``check`` works with the nest itself."""
import math

PARAMS = {'a2': (7, 4), 'k': 2, 'c2': (2, 3)}
ANSWER = 'bca'
VARIANTS = [{'k': 5}, {'c2': (1, 2), 'a2': (4, 2)}, {'k': 3, 'a2': (4, 2)}]


def solve(a2, k, c2):
    # b = √(kb) gives b = k
    values = {'a': math.sqrt(a2[0] + a2[1] * math.sqrt(3)), 'b': k, 'c': sum(map(math.sqrt, c2))}
    return ''.join(sorted(values, key=values.get))


def check(a2, k, c2):
    b = 1.0
    for _ in range(100):
        b = math.sqrt(k * b)
    squares = {'a': a2[0] + a2[1] * 3 ** 0.5, 'b': b * b, 'c': c2[0] + c2[1] + 2 * (c2[0] * c2[1]) ** 0.5}
    return ''.join(n for v, n in sorted(((1 / v, n) for n, v in squares.items()), reverse=True))
