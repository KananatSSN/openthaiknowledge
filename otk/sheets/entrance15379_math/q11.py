"""ข้อ 11 — √2 + √6 = √2(1 + √3), so |x − 1| ≤ 2 and A = [−1, 3]; 3/(x − 1) ≤ 0 gives B = (−∞, 1), and A − B = [1, 3].

``check`` tests fine steps of x."""
from math import sqrt

PARAMS = {'k': 2, 'c': 1}
ANSWER = 4
VARIANTS = [{'k': 3}, {'c': 5}]


def solve(k=2, c=1):
    return 2 * c + k


def check(k=2, c=1):
    xs = [i / 8 for i in range(-80, 161)]
    A = [x for x in xs if (1 + sqrt(3)) * sqrt(abs(x - c)) <= sqrt(k) + sqrt(3 * k) + 1e-9]
    left = [x for x in A if not (x != c and (x + 2) / (x - c) <= 1)]
    return left[0] + left[-1]
