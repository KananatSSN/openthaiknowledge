"""ข้อ 26 — 428 + 236.

``check`` tries the circle; d is the 236."""
PARAMS = {'d': 236}
ANSWER = 664
VARIANTS = [{'d': 214}]


def solve(d=236):
    return 428 + d


def check(d=236):
    found = {c + d + 428 - c for c in range(100, 329)}
    return found.pop() if len(found) == 1 else None

