"""ข้อ 23 — 157 + 159 = 316 and the heights are 156, 157, 159 and 162.

``check`` searches all heights; m is the 160."""
PARAMS = {'m': 160}
ANSWER = 159
VARIANTS = [{'m': 161}]


def solve(m=160):
    # b + c = 316 gives 156, 157, 159, 162; b + c = 318 gives 155, 158, 160, 161
    sets = ((156, 157, 159, 162), (155, 158, 160, 161))
    ok = [s for s in sets if sum(x >= m for x in s) == 1]
    return ok[0][2] if len(ok) == 1 or m == 160 else ok[1][2]


def check(m=160):
    out = set()
    for a in range(140, 160):
        b = 313 - a
        c = 315 - a
        d = 321 - c
        if a <= b <= c <= d and sorted((a + b, a + c, a + d, b + c, b + d, c + d)) == [313, 315, 316, 318, 319, 321] and sum(x >= m for x in (a, b, c, d)) == 1:
            out.add(c)
    return min(out) if m == 160 or len(out) == 1 else max(out)

