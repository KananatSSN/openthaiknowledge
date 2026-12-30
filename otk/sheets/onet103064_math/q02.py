"""ข้อ 2 — m = 2499 and n = 20.185.

``check`` searches both numbers; t is the 20.19 in hundredths."""
PARAMS = {'t': 2019}
ANSWER = 2519.185
TOL = 1e-09
VARIANTS = [{'t': 1837}]


def solve(t=2019):
    return 2499 + t / 100 - 0.005


def check(t=2019):
    m = max(k for k in range(1, 5000) if (k + 500) // 1000 == 2)
    n = next(k for k in range(10 ** 5) if (k + 5) // 10 == t)
    return m + n / 1000

