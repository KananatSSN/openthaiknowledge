"""ข้อ 30 — a_n = 3^(n²), so the sum is −n(n + 1)(2n + 1)/6 = −91 and n = 6.

``check`` builds the terms; S is the size of the sum."""
PARAMS = {'S': 91}
ANSWER = 6
VARIANTS = [{'S': 385}]


def solve(S=91):
    return next(n for n in range(1, 100) if n * (n + 1) * (2 * n + 1) == 6 * S)


def check(S=91):
    a, n, total = 1, 0, 0
    while total < S:
        n += 1
        a *= 3 ** (2 * n - 1)
        power, rest = 0, a
        while rest > 1:
            rest //= 3
            power += 1
        total += power
    assert total == S
    return n
