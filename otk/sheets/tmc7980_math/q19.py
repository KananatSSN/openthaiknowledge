"""ข้อ 19 — aaaa = a · 11 · 101 has 4τ(a) divisors, so τ(a) = 4: a = 6 or 8, with the sum 14.

``check`` counts the divisors directly; d is the 16."""
PARAMS = {'d': 16}
ANSWER = 14
VARIANTS = [{'d': 8}]


def solve(d=16):
    return sum(a for a in range(1, 10) if 4 * sum(a % k == 0 for k in range(1, a + 1)) == d)


def check(d=16):
    return sum(a for a in range(1, 10) if sum(1111 * a % k == 0 for k in range(1, 1111 * a + 1)) == d)
