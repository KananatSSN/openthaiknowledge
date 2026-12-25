"""ข้อ 9 — a(a − 1) + b(b − 1) = ½(a + b)(a + b − 1) comes to (a − b)² = a + b: choice 4.

``n`` is a + b, for which the stem gives no number; 9 fits, with 6 and 3. The answer is (a − b)². ``check`` lists the pairs."""
from itertools import combinations

PARAMS = {'n': 9}
ANSWER = 9
VARIANTS = [{'n': 4}, {'n': 16}, {'n': 25}]


def solve(n):
    return n


def check(n):
    for a in range(n + 1):
        pairs = list(combinations([k < a for k in range(n)], 2))
        if 2 * sum(p == q for p, q in pairs) == len(pairs):
            return (a - (n - a)) ** 2
    return None
