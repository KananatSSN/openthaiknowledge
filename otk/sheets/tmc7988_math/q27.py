"""ข้อ 27 — abba needs 9 | a + b and 4 | ba: 2772 and 6336, together 9108.

``check`` goes through all four-digit numbers; m is the 36."""
PARAMS = {'m': 36}
ANSWER = 9108
VARIANTS = [{'m': 45}]


def solve(m=36):
    return sum(v for v in (1001 * a + 110 * b for a in range(1, 10) for b in range(10)) if v % m == 0)


def check(m=36):
    return sum(n for n in range(1000, 10000) if n % m == 0 and str(n) == str(n)[::-1])

