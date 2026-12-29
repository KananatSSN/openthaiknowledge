"""ข้อ 1 — A ∩ B has at most 100 members and C can be placed outside it: 100.

``check`` tries every size of A ∩ B and every overlap with C."""
PARAMS = {'a': 120, 'b': 100, 'c': 80}
ANSWER = 100
VARIANTS = [{'a': 70, 'b': 90, 'c': 80}]


def solve(a=120, b=100, c=80):
    return min(a, b)


def check(a=120, b=100, c=80):
    return max(both - inside for both in range(min(a, b) + 1) for inside in range(min(both, c) + 1))
