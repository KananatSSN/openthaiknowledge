"""ข้อ 6 — 7429 = 2431 · 3 + 136, 2431 = 136 · 17 + 119, 136 = 119 + 17, 119 = 17 · 7: the sum is 28.

``check`` counts subtractions, which add up to the sum of the quotients; n is the 7429."""
PARAMS = {'n': 7429}
ANSWER = 28
VARIANTS = [{'n': 5000}]


def solve(n=7429):
    a, b, total = n, 2431, 0
    while b:
        total += a // b
        a, b = b, a % b
    return total


def check(n=7429):
    a, b, count = n, 2431, 0
    while a and b:
        a, b = (a - b, b) if a >= b else (a, b - a)
        count += 1
    return count
