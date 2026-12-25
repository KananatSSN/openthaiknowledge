"""ข้อ 5 — n(C) = 100 − 35 = 65 and n(A ∪ B) = 100 − 9 = 91, so n(A) + n(B) = 134 and n(A ∩ B) = 134 − 91 = 43.

``check`` shares n(A ∩ B) between the part outside C and the part inside C in every way that gives the total."""
PARAMS = {'total': 199, 'union': 100, 'not_c': 35, 'only_c': 9}
ANSWER = 43
VARIANTS = [{'total': 180}, {'not_c': 50}, {'total': 120, 'union': 70, 'not_c': 20, 'only_c': 15}]


def solve(total, union, not_c, only_c):
    return total - (union - not_c) - (union - only_c)


def check(total, union, not_c, only_c):
    inside = union - not_c - only_c                      # in C and in A or B
    found = set()
    for i in range(not_c + 1):
        for j in range(inside + 1):
            # members of A or B are counted once, those of both twice
            if (not_c + i) + (inside + j) + (inside + only_c) == total:
                found.add(i + j)
    return found.pop() if len(found) == 1 else None
