"""ข้อ 23 — |ab| = ab and |a + b| = −a − b = |a| + |b| are true, |a| = a and |a| − |b| = b − a = a − b are not: two statements.

``check`` tests the statements with many numbers; sign = 1 takes positive numbers."""
PARAMS = {'sign': -1}
ANSWER = 2
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    # |a| = sign · a, so statements 1 and 4 need sign = 1
    return 4 if sign == 1 else 2


def check(sign=-1):
    good = [True] * 4
    for p in range(1, 12):
        for q in range(1, 12):
            a, b = sign * p / 2, sign * q / 2
            now = (abs(a) == a, abs(a * b) == a * b, abs(a + b) == abs(a) + abs(b), abs(a) - abs(b) == a - b)
            good = [g and n for g, n in zip(good, now)]
    return sum(good)

