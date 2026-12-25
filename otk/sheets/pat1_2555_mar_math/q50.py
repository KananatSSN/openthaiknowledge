"""ข้อ 50 — a³ − c² = 4: only (2, 2), as (5, 11) is too big; 2ᵇ − d² = 7: (3, 1), (4, 3), (5, 5) and (7, 11) is too big, so 3; e³ − f² = −1: (0, 1) and (2, 3),
2. The product is 1·3·2 = 6.

``k`` are the 4, 7 and −1. ``check`` lists the pairs of digits from the squares."""
PARAMS = {'k': (4, 7, -1)}
ANSWER = 6
VARIANTS = [{'k': (0, 7, -1)}, {'k': (4, 0, 0)}, {'k': (-1, -1, -1)}]


def solve(k):
    squares = {v * v for v in range(10)}
    n1 = sum(a ** 3 - k[0] in squares for a in range(10))
    n2 = sum(2 ** b - k[1] in squares for b in range(10))
    n3 = sum(e ** 3 - k[2] in squares for e in range(10))
    return n1 * n2 * n3


def check(k):
    D = range(10)
    return (len([1 for a in D for c in D if a * a * a == c * c + k[0]])
            * len([1 for b in D for d in D if 1 << b == d * d + k[1]])
            * len([1 for e in D for f in D if e * e * e == f * f + k[2]]))
