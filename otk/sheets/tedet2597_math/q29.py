"""ข้อ 29 — 100,000 pianos, and one tuner manages 1,000 a year.

``check`` counts the hours; h is the 2 hours."""
PARAMS = {'h': 2}
ANSWER = 100
VARIANTS = [{'h': 4}]


def solve(h=2):
    return 3000000 // 3 // 10 * h // (8 * 5 * 50)


def check(h=2):
    hours = sum(h for _ in range(100000))
    return hours / (50 * 5 * 8)

