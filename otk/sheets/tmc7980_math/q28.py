"""ข้อ 28 — abcba is divisible by 11 when 2a − 2b + c is; with c = 2k the digit b is the remainder of a + k, which must not be 10: 45 − 4 = 41.

``check`` tests all five-digit numbers; m is the 11."""
PARAMS = {'m': 11}
ANSWER = 41
VARIANTS = [{'m': 9}]


def solve(m=11):
    return sum((10001 * a + 1010 * b + 200 * k) % m == 0 for a in range(1, 10) for b in range(10) for k in range(5))


def check(m=11):
    return sum(str(n) == str(n)[::-1] and n // 100 % 2 == 0 for n in range(10000 + -10000 % m, 100000, m))
