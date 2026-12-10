"""ข้อ 1 — paying 20 baht with 8 change makes one packet 12 baht, so 3 packets cost 36 baht.

The answer is k × (paid − change). ``check`` adds the price k times."""

PARAMS = {'paid': 20, 'change': 8, 'k': 3}
ANSWER = 36
VARIANTS = [{'change': 5}, {'k': 4}, {'paid': 50, 'change': 14, 'k': 2}]


def solve(paid=20, change=8, k=3):
    return k * (paid - change)


def check(paid=20, change=8, k=3):
    t = 0
    for _ in range(k):
        t += paid - change
    return t
