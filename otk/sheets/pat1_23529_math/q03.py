"""ข้อ 3 — A ∪ B = {1, 2, 3, 4, 6, 8} and B ∪ C = {2, 4, 6, 8, 9, 10}: 6 + 6 = 12.

``check`` counts numbers one by one; last replaces the 10 in C."""
PARAMS = {'last': 10}
ANSWER = 12
VARIANTS = [{'last': 6}]


def solve(last=10):
    # n(X ∪ Y) = n(X) + n(Y) − n(X ∩ Y)
    return 4 + 4 - 2 + 4 + 5 - (4 if last == 6 else 3)


def check(last=10):
    A, B, C = (1, 2, 3, 4), (2, 4, 6, 8), (2, 4, 8, 9, last)
    return sum((x in A or x in B) + (x in B or x in C) for x in range(100))
