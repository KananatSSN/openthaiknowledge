"""ข้อ 11 — The differences 3, 5, 7, 9, … grow by 2, so term n is n² + 1 and term 10 is 101.

``check`` adds the differences one at a time."""
PARAMS = {'first': 2, 'gap': 3, 'growth': 2, 'n': 10}
ANSWER = 101
VARIANTS = [{'n': 15}, {'first': 5}, {'growth': 4, 'n': 8}]


def solve(first=2, gap=3, growth=2, n=10):
    return first + (n - 1) * gap + growth * (n - 1) * (n - 2) // 2


def check(first=2, gap=3, growth=2, n=10):
    term = first
    for _ in range(n - 1):
        term, gap = term + gap, gap + growth
    return term
