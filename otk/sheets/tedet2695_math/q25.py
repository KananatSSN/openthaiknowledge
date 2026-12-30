"""ข้อ 25 — 4364 − 3115 = 1249 men: 2 · 500, 2 · 100, 4 · 10, 9 · 1.

``check`` takes the signs away one by one; w is the number of women for Pattaya."""
PARAMS = {'w': 589}
ANSWER = 4
VARIANTS = [{'w': 593}]


def solve(w=589):
    men = 4 * (502 + w) - 5 * 623
    return men % 100 // 10


def check(w=589):
    men = sum([502 + w] * 4) - sum([623] * 5)
    used = {}
    for sign in (500, 100, 10, 1):
        while men >= sign:
            men -= sign
            used[sign] = used.get(sign, 0) + 1
    return used.get(10, 0)

