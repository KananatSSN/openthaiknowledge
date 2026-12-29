"""ข้อ 4 — A − (A ∩ B) are the 25 even numbers without the 8 multiples of 6: 17.

``check`` counts them."""

PARAMS = {'n': 50, 'a': 2, 'b': 3}
ANSWER = 17
VARIANTS = [{'n': 80}, {'b': 5}, {'n': 100, 'a': 3, 'b': 4}]


def solve(n=50, a=2, b=3):
    return n // a - n // (a * b)                      # a and b have no common factor


def check(n=50, a=2, b=3):
    return sum(k % a == 0 and k % b != 0 for k in range(1, n + 1))
