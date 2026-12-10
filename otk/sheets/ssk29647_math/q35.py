"""ข้อ 1.35 — row n ends at n², so 145 opens row 13; the entry below m in row n is m + 2n: 145 + 26 = 171.

The answer is the number below. ``check`` builds the centred rows."""

PARAMS = {'m': 145}
ANSWER = 171
VARIANTS = [{'m': 150}, {'m': 10}, {'m': 50}]


def solve(m=145):
    import math
    n = math.isqrt(m - 1) + 1
    return m + 2 * n


def check(m=145):
    rows, k, n = [], 1, 1
    while k <= m + 100:
        rows.append(list(range(k, k + 2 * n - 1)))
        k += 2 * n - 1
        n += 1
    for i, r in enumerate(rows):
        if m in r:
            pos = r.index(m) - (len(r) // 2)              # offset from the row's centre
            nxt = rows[i + 1]
            return nxt[len(nxt) // 2 + pos]
    return None
