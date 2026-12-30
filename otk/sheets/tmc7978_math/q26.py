"""ข้อ 26 — n²/(n + 1) = n − 1 + 1/(n + 1), so the sum is 24 + 25 + … + 61 = 1615.

``check`` adds the terms; first and last are the 25 and the 62."""
PARAMS = {'first': 25, 'last': 62}
ANSWER = 1615
VARIANTS = [{'first': 10, 'last': 20}]


def solve(first=25, last=62):
    return (first - 1 + last - 1) * (last - first + 1) // 2


def check(first=25, last=62):
    return sum(n ** 2 // (n + 1) for n in range(first, last + 1))

