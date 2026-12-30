"""ข้อ 21 — 13 + 13 − 6.

``check`` lays the shapes one by one; n is the 32."""
PARAMS = {'n': 32}
ANSWER = 20
VARIANTS = [{'n': 38}]


def solve(n=32):
    row = ('STCST' * n)[:n]
    return n - 2 * row.count('C')


def check(n=32):
    a = sum(k % 5 in (1, 4) for k in range(1, n + 1))
    b = sum(k % 5 in (2, 0) for k in range(1, n + 1))
    c = sum(k % 5 == 3 for k in range(1, n + 1))
    return a + b - c

