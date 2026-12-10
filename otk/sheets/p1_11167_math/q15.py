"""ข้อ 15 — ต้า is younger than แต้ม, and แต้ม is taller than บอย so บอย is younger too: แต้ม was born first (option 2).

Facts are pairs (older, younger) after turning "taller means older". The answer is the only person older than everyone else. ``check`` tries every birth order and keeps the eldest of those that fit."""

PARAMS = {'people': ['ต้า', 'แต้ม', 'บอย'], 'older': [('แต้ม', 'ต้า'), ('แต้ม', 'บอย')]}
ANSWER = "แต้ม"
VARIANTS = [{'older': [('บอย', 'ต้า'), ('บอย', 'แต้ม')]}, {'older': [('ต้า', 'แต้ม'), ('ต้า', 'บอย')]}, {'older': [('แต้ม', 'ต้า'), ('ต้า', 'บอย')]}]


def solve(people=['ต้า', 'แต้ม', 'บอย'], older=[('แต้ม', 'ต้า'), ('แต้ม', 'บอย')]):
    tops = [p for p in people if all(any(o == p and y == q for o, y in older) for q in people if q != p)]
    if tops:
        return tops[0]
    younger = {y for _, y in older}
    rest = [p for p in people if p not in younger]
    return rest[0] if len(rest) == 1 else None


def check(people=['ต้า', 'แต้ม', 'บอย'], older=[('แต้ม', 'ต้า'), ('แต้ม', 'บอย')]):
    from itertools import permutations
    eldest = set()
    for order in permutations(people):
        if all(order.index(o) < order.index(y) for o, y in older):
            eldest.add(order[0])
    return eldest.pop() if len(eldest) == 1 else None
