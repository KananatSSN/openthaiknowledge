"""ข้อ 26 — 1 November is a Friday.

``check`` counts the days from January; w is the weekday of the first day, with Sunday 0, and n the number of days."""
PARAMS = {'w': 5, 'n': 30}
ANSWER = 11
VARIANTS = [{'w': 1, 'n': 30}]


def solve(w=5, n=30):
    size = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    good = [m for m in range(1, 13) if size[m - 1] == n and (2 + sum(size[:m - 1])) % 7 == w]
    assert len(good) == 1
    return good[0]


def check(w=5, n=30):
    # shifts of the first days against January
    shift = {4: 6, 6: 4, 9: 0, 11: 3} if n == 30 else {1: 0, 3: 3, 5: 1, 7: 6, 8: 2, 10: 0, 12: 5}
    good = [m for m, s in shift.items() if (s - (w - 2)) % 7 == 0]
    return good[0] if len(good) == 1 else None

