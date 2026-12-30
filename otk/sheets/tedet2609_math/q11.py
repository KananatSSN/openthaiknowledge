"""ข้อ 11 — A is a square and B a triangle.

``check`` fits the row of five shapes to the picture; p lists the places of A and B."""
PARAMS = {'p': (7, 14)}
ANSWER = 7
VARIANTS = [{'p': (7, 15)}]


def solve(p=(7, 14)):
    return sum((0, 4, 4, 3, 5)[(n - 1) % 5] for n in p)


def check(p=(7, 14)):
    seen = {1: 0, 2: 4, 3: 4, 4: 3, 5: 5, 6: 0, 8: 4, 9: 3, 10: 5, 11: 0, 12: 4, 13: 4}
    total = 0
    for n in p:
        total += {v for k, v in seen.items() if k % 5 == n % 5}.pop()
    return total

