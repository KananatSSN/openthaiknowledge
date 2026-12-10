"""ข้อ 9 — the second Saturday of a month falls on day 8 to 14; of the options only 8 January fits (option 2).

The answer is the 1-based option that can be the k-th Saturday (day 7k − 6 to 7k). ``check`` tries every weekday for the 1st and lists the k-th Saturdays."""

PARAMS = {'opts': [5, 8, 15, 16], 'k': 2}
ANSWER = 2
VARIANTS = [{'k': 3, 'opts': [5, 8, 16, 22]}, {'opts': [8, 5, 15, 16]}, {'k': 1, 'opts': [5, 8, 15, 16]}]


def solve(opts=[5, 8, 15, 16], k=2):
    ok = [i + 1 for i, d in enumerate(opts) if 7 * k - 6 <= d <= 7 * k]
    return ok[0] if len(ok) == 1 else None


def check(opts=[5, 8, 15, 16], k=2):
    can = set()
    for first_sat in range(1, 8):
        can.add(first_sat + 7 * (k - 1))
    ok = [i + 1 for i, d in enumerate(opts) if d in can]
    return ok[0] if len(ok) == 1 else None
