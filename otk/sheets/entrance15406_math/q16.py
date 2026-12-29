"""ข้อ 16 — (60 · 158 − 40 · 162)/20 = 150.

``check`` tries heights."""
PARAMS = {'boys': 162}
ANSWER = 150
VARIANTS = [{'boys': 160}]


def solve(boys=162):
    return (60 * 158 - 40 * boys) / 20


def check(boys=162):
    r = [g for g in range(100, 200) if (40 * boys + 20 * g) / 60 == 158]
    return r[0] if len(r) == 1 else None
