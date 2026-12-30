"""ข้อ 26 — n³/(n + 1)² = n − 2 + (3n + 2)/(n + 1)², and the last part is below 1, so the sum is 23 + 24 + … + 60 = 1577.

``check`` adds the terms; first and last are the 25 and the 62."""
PARAMS = {'first': 25, 'last': 62}
ANSWER = 1577
VARIANTS = [{'first': 10, 'last': 20}]


def solve(first=25, last=62):
    return (first - 2 + last - 2) * (last - first + 1) // 2


def check(first=25, last=62):
    return sum(n ** 3 // (n + 1) ** 2 for n in range(first, last + 1))

