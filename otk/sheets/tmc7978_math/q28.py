"""ข้อ 28 — abcba is divisible by 4 when ba is: b even with a = 4 or 8, b odd with a = 2 or 6; 20 pairs and 10 values of c: 200.

``check`` tests the five-digit multiples; m is the 4."""
PARAMS = {'m': 4}
ANSWER = 200
VARIANTS = [{'m': 25}]


def solve(m=4):
    return 10 * sum((10 * b + a) % m == 0 for a in range(1, 10) for b in range(10))


def check(m=4):
    return sum(str(n) == str(n)[::-1] for n in range(10000 + -10000 % m, 100000, m))

