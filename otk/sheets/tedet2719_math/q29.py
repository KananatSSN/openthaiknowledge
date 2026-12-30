"""ข้อ 29 — The red number divides 108 and is not 108.

``check`` tries every division of the marbles; n is the number of marbles."""
PARAMS = {'n': 108}
ANSWER = 11
VARIANTS = [{'n': 100}]


def solve(n=108):
    return sum(n % d == 0 for d in range(1, n))


def check(n=108):
    return sum((n - red) % red == 0 for red in range(1, n) if n - red > 0)

