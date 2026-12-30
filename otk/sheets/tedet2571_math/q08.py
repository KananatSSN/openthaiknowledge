"""ข้อ 8 — 5(15 − a − b) + a − 2b = p gives 4a + 7b = 75 − p.

``check`` tries every number of draws and losses; p is the 25 points."""
PARAMS = {'p': 25}
ANSWER = 50
VARIANTS = [{'p': 32}]


def solve(p=25):
    return 75 - p


def check(p=25):
    out = {4 * a + 7 * b for a in range(16) for b in range(16 - a) if 5 * (15 - a - b) + a - 2 * b == p}
    return out.pop() if len(out) == 1 else None

