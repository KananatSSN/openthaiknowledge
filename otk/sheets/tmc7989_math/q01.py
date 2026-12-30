"""ข้อ 1 — (a − b)(a² + ab + b²) = a³ − b³ = 10¹² − 10³ = 999999999000, nine nines.

``check`` multiplies the numbers; b is the 10."""
PARAMS = {'b': 10}
ANSWER = 9
VARIANTS = [{'b': 100}]


def solve(b=10):
    return str(10000 ** 3 - b ** 3).count('9')


def check(b=10):
    n, count = (10000 - b) * (10000 ** 2 + 10000 * b + b * b), 0
    while n:
        n, d = divmod(n, 10)
        count += d == 9
    return count

