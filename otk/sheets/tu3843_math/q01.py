"""ข้อ 1 — n(n − 1)(n − 2)(n − 3) + 1 = (n² − 3n + 1)², so the root is 80,775,155; its last three digits 1, 5, 5 multiply to 25.

The answer is the product of the last three digits. ``check`` takes the integer square root."""

PARAMS = {'n': 8989}
ANSWER = 25
VARIANTS = [{'n': 1234}, {'n': 100}, {'n': 7777}]


def solve(n=8989):
    r = n * n - 3 * n + 1
    d = r % 1000
    return (d // 100) * (d // 10 % 10) * (d % 10)


def check(n=8989):
    import math
    N = n * (n - 1) * (n - 2) * (n - 3) + 1
    r = math.isqrt(N)
    assert r * r == N
    s = str(r)[-3:].rjust(3, "0")
    return int(s[0]) * int(s[1]) * int(s[2])
