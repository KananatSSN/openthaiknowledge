"""ข้อ 15 — (20 × 150) − 1,750 = 1,250 baht more (option 3). The answer is the value of that number sentence. ``check`` prices the chickens one by one."""

PARAMS = {'n': 20, 'p': 150, 'have': 1750}
ANSWER = 1250
VARIANTS = [{'n': 25}, {'have': 2000}, {'n': 12, 'p': 85, 'have': 600}]


def solve(n=20, p=150, have=1750):
    return n * p - have


def check(n=20, p=150, have=1750):
    t = 0
    for _ in range(n):
        t += p
    return t - have
