"""ข้อ 4 — n(n + 1)/2 is a multiple of 5 for n ≡ 0 or 4 (mod 5): 199 + 200 = 399.

``check`` adds up the numbers; last is the 999."""
PARAMS = {'last': 999}
ANSWER = 399
VARIANTS = [{'last': 500}]


def solve(last=999):
    return last // 5 + (last + 1) // 5


def check(last=999):
    t = count = 0
    for n in range(1, last + 1):
        t += n
        count += t % 5 == 0
    return count
