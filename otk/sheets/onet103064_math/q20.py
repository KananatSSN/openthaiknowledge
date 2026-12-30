"""ข้อ 20 — The two months share 16 %, so 8 % of 1500 are 120.

``check`` takes the other months away; n is the 1500."""
PARAMS = {'n': 1500}
ANSWER = 120
VARIANTS = [{'n': 2000}]


def solve(n=1500):
    return n * 8 // 100


def check(n=1500):
    rest = n - sum(n * p // 100 for p in (40, 20, 18, 6))
    return rest // 2
