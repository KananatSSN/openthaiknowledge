"""ข้อ 29 — a lollipop is 12 ÷ 2 = 6 baht and a sweet 9 ÷ 3 = 3 baht: 9 baht together.

The answer is p1/n1 + p2/n2. ``check`` finds each unit price by search."""

PARAMS = {'n1': 2, 'p1': 12, 'n2': 3, 'p2': 9}
ANSWER = 9
VARIANTS = [{'p1': 14}, {'p2': 12}, {'n1': 4, 'p1': 20, 'n2': 5, 'p2': 10}]


def solve(n1=2, p1=12, n2=3, p2=9):
    return p1 // n1 + p2 // n2 if p1 % n1 == 0 and p2 % n2 == 0 else None


def check(n1=2, p1=12, n2=3, p2=9):
    u1 = [x for x in range(1, p1 + 1) if x * n1 == p1]
    u2 = [x for x in range(1, p2 + 1) if x * n2 == p2]
    return u1[0] + u2[0] if u1 and u2 else None
