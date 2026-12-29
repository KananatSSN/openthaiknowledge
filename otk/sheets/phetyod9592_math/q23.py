"""ข้อ 23 — Count zeros by place: units 555, tens 550, hundreds 500, thousands 0 → 1605.

``check`` writes the numbers out."""
PARAMS = {'n': 5555}
ANSWER = 1605
VARIANTS = [{'n': 999}]


def solve(n=5555):
    total, p = 0, 1
    while p <= n:
        high, digit, low = n // (10 * p), n // p % 10, n % p
        total += high * p if digit else (high - 1) * p + low + 1
        p *= 10
    return total


def check(n=5555):
    return sum(str(k).count('0') for k in range(1, n + 1))
