"""ข้อ 13 — n divides 3399 − 24 = 3375 = 3³ · 5³ and n > 24 (a remainder is smaller than the divisor); 3375 has 16 divisors,
5 of them at most 24 (1, 3, 5, 9, 15), so 11.

The answer is |S|. ``solve`` counts the divisors from the factorisation; ``check`` tries every n."""

PARAMS = {'N': 3399, 'r': 24}
ANSWER = 11
VARIANTS = [{'r': 4}, {'N': 1000, 'r': 10}, {'N': 500, 'r': 20}]


def solve(N=3399, r=24):
    M = N - r
    divs = [d for d in range(1, int(M ** 0.5) + 1) if M % d == 0]
    divs = set(divs) | {M // d for d in divs}
    return sum(1 for d in divs if d > r)


def check(N=3399, r=24):
    return sum(1 for n in range(1, N + 1) if N % n == r)
