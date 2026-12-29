"""ข้อ 1 — The odd numbers 5, 7, …, 33 are 15 in number; 9, 15, 21, 27 and 33 are multiples of 3, which leaves 10.

``check`` lists the numbers."""

PARAMS = {'lo': 3, 'hi': 35, 'k': 3}
ANSWER = 10
VARIANTS = [{'hi': 51}, {'k': 5}, {'lo': 10, 'hi': 100, 'k': 7}]


def solve(lo=3, hi=35, k=3):
    # odd numbers below n: n // 2; odd multiples of the odd number k below n: ((n − 1) // k + 1) // 2
    def odd(n):
        return n // 2 - ((n - 1) // k + 1) // 2
    return odd(hi) - odd(lo + 1)


def check(lo=3, hi=35, k=3):
    A = {n for n in range(lo + 1, hi) if n % 2}
    return len({n for n in A if n % k})
