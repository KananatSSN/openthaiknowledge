"""ข้อ 36 — pupils 1 and 4 wear white and no two whites stand together, so the third white is 6: reds are 2, 3 and 5.

The answer is the red places. ``solve`` reasons from the fixed whites; ``check`` tries every way to give out the hats."""

PARAMS = {'n': 6, 'white': (1, 4)}
ANSWER = (2, 3, 5)
VARIANTS = [{'white': (1, 3)}, {'white': (2, 4)}, {'white': (1, 6)}]


def solve(n=6, white=(1, 4)):
    ws = set(white)
    free = [p for p in range(1, n + 1) if p not in ws and all(abs(p - w) > 1 for w in ws)]
    if len(free) != n // 2 - len(ws):
        return None
    ws |= set(free)
    return tuple(p for p in range(1, n + 1) if p not in ws)


def check(n=6, white=(1, 4)):
    from itertools import combinations
    out = []
    for ws in combinations(range(1, n + 1), n // 2):
        if set(white) <= set(ws) and all(b - a > 1 for a, b in zip(ws, ws[1:])):
            out.append(tuple(p for p in range(1, n + 1) if p not in ws))
    return out[0] if len(out) == 1 else None
