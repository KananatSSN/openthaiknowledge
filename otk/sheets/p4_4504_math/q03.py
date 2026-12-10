"""ข้อ 3 — only 7.30 and 11.40 are both before noon (option 1).

Each option is a pair of 24-hour times (hours, minutes). The answer is the 1-based option with both times before 12.00. ``check`` compares minutes since midnight with 720."""

PARAMS = {'opts': [((7, 30), (11, 40)), ((8, 50), (12, 5)), ((10, 50), (16, 40)), ((17, 5), (18, 0))]}
ANSWER = 1
VARIANTS = [{'opts': [((8, 50), (12, 5)), ((7, 30), (11, 40)), ((10, 50), (16, 40)), ((17, 5), (18, 0))]}, {'opts': [((7, 30), (12, 40)), ((8, 50), (11, 5)), ((10, 50), (16, 40)), ((17, 5), (18, 0))]}, {'opts': [((13, 30), (11, 40)), ((8, 50), (12, 5)), ((10, 50), (16, 40)), ((6, 5), (9, 0))]}]


def solve(opts=[((7, 30), (11, 40)), ((8, 50), (12, 5)), ((10, 50), (16, 40)), ((17, 5), (18, 0))]):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a[0] < 12 and b[0] < 12]
    return ok[0] if len(ok) == 1 else None


def check(opts=[((7, 30), (11, 40)), ((8, 50), (12, 5)), ((10, 50), (16, 40)), ((17, 5), (18, 0))]):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if max(a[0] * 60 + a[1], b[0] * 60 + b[1]) < 720]
    return ok[0] if len(ok) == 1 else None
