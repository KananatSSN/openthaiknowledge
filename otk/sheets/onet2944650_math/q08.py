"""ข้อ 8 — A = {5, 7, 9, 11, 13}; only 9 is not prime.

``check`` counts divisors."""
PARAMS = {'top': 14}
ANSWER = 9
VARIANTS = [{'top': 16}]                        # 9 and 15


def solve(top=14):
    odd, prime = set(range(5, top, 2)), {5, 7, 11, 13}
    return sum(odd - prime)


def check(top=14):
    return sum(n for n in range(5, top) if n % 2 and sum(n % d == 0 for d in range(1, n + 1)) > 2)
