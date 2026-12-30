"""ข้อ 15 — 1 is neither prime nor composite, 4 is composite while P(1) is false, and Q(1) is false: only 3 is true.

``check`` tests the statements by counting divisors; low is the least element of the universe."""
PARAMS = {'low': 1}
ANSWER = '3'
VARIANTS = [{'low': 2}]


def solve(low=1):
    return '1, 3' if low > 1 else '3'


def check(low=1):
    def divisors(n):
        return sum(n % d == 0 for d in range(1, n + 1))

    def P(n):
        return divisors(n) == 2

    def Q(n):
        return divisors(n) > 2
    U = range(low, 6)
    good = (all(P(x) or Q(x) for x in U), all(not Q(x) or P(1) for x in U), all(not Q(1) or P(x) for x in U))
    return ', '.join(k for k, ok in zip('123', good) if ok)
