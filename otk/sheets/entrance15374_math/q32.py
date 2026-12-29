"""ข้อ 32 — the squares are least at the mean 36/6 = 6, the absolute values at any median from 4 to 6, so b = 5 works too.

``a`` and ``b`` are the values claimed in (ก) and (ข). The answer lists the true statements. ``check`` tries a fine grid."""
DATA = (3, 4, 6, 13, 8, 2)
PARAMS = {'data': DATA, 'a': 6, 'b': 5}
ANSWER = 'ก, ข'
VARIANTS = [{'a': 5}, {'b': 7}]


def solve(data=DATA, a=6, b=5):
    row, n = sorted(data), len(data)
    first = a * n == sum(row)
    second = row[(n - 1) // 2] <= b <= row[n // 2]
    return ', '.join(s for s, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'


def check(data=DATA, a=6, b=5):
    grid = [i / 20 for i in range(20 * max(data) + 1)]
    first = all(sum((x - a) ** 2 for x in data) <= sum((x - g) ** 2 for x in data) + 1e-9 for g in grid)
    second = all(sum(abs(x - b) for x in data) <= sum(abs(x - g) for x in data) + 1e-9 for g in grid)
    return ', '.join(s for s, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
