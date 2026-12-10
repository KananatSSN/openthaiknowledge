"""ข้อ 3 — ค.ร.น.(n, 252) ≥ n ≥ ห.ร.ม.(1260, n), so equality needs 252 | n and n | 1260: the largest n is 1260, digit sum 9.

The answer is n's digit sum. ``check`` tries every n."""

PARAMS = {'a': 252, 'b': 1260}
ANSWER = 9
VARIANTS = [{'b': 2520}, {'a': 180}, {'a': 84, 'b': 504}]


def solve(a=252, b=1260):
    return sum(int(c) for c in str(b)) if b % a == 0 else None


def check(a=252, b=1260):
    import math
    n = max(n for n in range(1, 3 * b + 1) if math.lcm(n, a) == math.gcd(b, n))
    return sum(int(c) for c in str(n))
