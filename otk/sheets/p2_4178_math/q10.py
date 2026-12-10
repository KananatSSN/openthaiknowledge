"""ข้อ 10 — one 399-baht table and two 259-baht chairs cost 399 + 518 = 917 baht (option 3).

The answer is n1 × p1 + n2 × p2. ``check`` buys one item at a time."""

PARAMS = {'n1': 1, 'p1': 399, 'n2': 2, 'p2': 259}
ANSWER = 917
VARIANTS = [{'n2': 4}, {'p1': 450}, {'n1': 2, 'p1': 125, 'n2': 3, 'p2': 85}]


def solve(n1=1, p1=399, n2=2, p2=259):
    return n1 * p1 + n2 * p2


def check(n1=1, p1=399, n2=2, p2=259):
    t = 0
    for _ in range(n1):
        t += p1
    for _ in range(n2):
        t += p2
    return t
