"""ข้อ 11 — 390 + 466 = 856.

``check`` looks each trip up in the table; s is the second distance."""
PARAMS = {'s': 14}
ANSWER = 856
VARIANTS = [{'s': 9}]


def solve(s=14):
    return 390 + (390 if s <= 10 else 466)


def check(s=14):
    table = {range(1, 11): 390, range(11, 21): 466}
    return sum(c for km in (8, s) for r, c in table.items() if km in r)

