"""ข้อ 24 — the lower circle is twice the product of the top two numbers, and the square is the lower circle plus 3:
7 and 0 give 0, so A = 3.

The answer is A. ``check`` confirms the rule on the three printed trees, then applies it."""

PARAMS = {'trees': ((1, 6, 12, 15), (3, 4, 24, 27), (5, 2, 20, 23)), 'last': (7, 0)}
ANSWER = 3
VARIANTS = [{'last': (2, 3)}, {'last': (4, 5)}, {'last': (6, 1)}]


def solve(trees=((1, 6, 12, 15), (3, 4, 24, 27), (5, 2, 20, 23)), last=(7, 0)):
    return 2 * last[0] * last[1] + 3


def check(trees=((1, 6, 12, 15), (3, 4, 24, 27), (5, 2, 20, 23)), last=(7, 0)):
    assert all(c == 2 * a * b and d == c + 3 for a, b, c, d in trees)
    c = sum(last[0] for _ in range(2 * last[1]))
    return c + 3
