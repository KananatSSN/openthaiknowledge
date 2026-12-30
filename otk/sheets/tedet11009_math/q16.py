"""ข้อ 16 — C + F = 132 and F = 2 · 48.

``check`` tests all marks; m is the mean 65."""
PARAMS = {'m': 65}
ANSWER = 36
VARIANTS = [{'m': 66}]


def solve(m=65):
    return 8 * m - 388 - 96


def check(m=65):
    known = (75, 48, 92, 35, 58, 80)
    out = []
    for F in range(101):
        C = 8 * m - sum(known) - F
        if 0 <= C <= 100 and F > max(*known, C) and any(F == 2 * x for x in (*known, C)):
            out.append(C)
    return out[0] if len(out) == 1 else None

