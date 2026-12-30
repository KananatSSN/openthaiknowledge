"""ข้อ 6 — 280 ÷ 40.

``check`` fills the bags one by one; n is the number of marbles."""
PARAMS = {'n': 280}
ANSWER = 7
VARIANTS = [{'n': 360}]


def solve(n=280):
    return -(-n // 40)


def check(n=280):
    bags = 0
    while n > 0:
        n -= 40
        bags += 1
    return bags

