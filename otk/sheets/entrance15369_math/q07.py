"""ข้อ 7 — A = {2, 3, 5, 7} and B = {−1, 1, 3, 5, 7, 9}: 24 pairs less the 3² with both parts in A and B.

``check`` builds both products."""
PARAMS = {'c': 20}
ANSWER = 15
VARIANTS = [{'c': 33}, {'c': 9}]


def solve(c=20):
    r = (16 + c) ** 0.5
    S = range(round(4 - r), round(4 + r) + 1)
    A = {x for x in S if x in (2, 3, 5, 7, 11)}
    B = {x for x in S if x % 2}
    return len(A) * len(B) - len(A & B) ** 2


def check(c=20):
    S = [x for x in range(-50, 51) if x * x <= 8 * x + c]
    A = [x for x in S if x > 1 and all(x % d for d in range(2, x))]
    B = [x for x in S if x % 2 == 1]
    return len({(a, b) for a in A for b in B} - {(b, a) for a in A for b in B})
