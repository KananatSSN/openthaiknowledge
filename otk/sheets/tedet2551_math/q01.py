"""ข้อ 1 — 105, 110, …, 195.

``check`` tests each number; h is the bound 200."""
PARAMS = {'h': 200}
ANSWER = 19
VARIANTS = [{'h': 300}]


def solve(h=200):
    return (h - 1) // 5 - 100 // 5


def check(h=200):
    return sum(n % 5 == 0 for n in range(101, h))

