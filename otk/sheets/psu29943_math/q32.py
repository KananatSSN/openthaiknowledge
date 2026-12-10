"""ข้อ 32 — gcd(3n², 6n + 3n³) = 3n·gcd(n, n² + 2) = 3n·gcd(n, 2): 3n for odd n (2n = 2030, n = 1015) and 6n for even n (5n = 2030,
n = 406). The sum is 1421.

The answer is the sum. ``solve`` uses the two cases; ``check`` tries every n."""

PARAMS = {'c': 2030}
ANSWER = 1421
VARIANTS = [{'c': 2026}, {'c': 1000}, {'c': 2569}]


def solve(c=2030):
    out = []
    if c % 2 == 0 and (c // 2) % 2 == 1:
        out.append(c // 2)
    if c % 5 == 0 and (c // 5) % 2 == 0:
        out.append(c // 5)
    return sum(out)


def check(c=2030):
    from math import gcd
    return sum(n for n in range(1, 3 * c) if gcd(3 * n * n, 6 * n + 3 * n ** 3) == n + c)
