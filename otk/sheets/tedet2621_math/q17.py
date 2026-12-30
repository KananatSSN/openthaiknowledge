"""ข้อ 17 — Every second place.

``check`` tries all ways to fill the box; n is the 3 balls in a row."""
PARAMS = {'n': 3}
ANSWER = 3
VARIANTS = [{'n': 4}]


def solve(n=3):
    return n


def check(n=3):
    best = 0
    for m in range(2 ** (2 * n)):
        on = {divmod(k, n) for k in range(2 * n) if m >> k & 1}
        if not any((r + 1, c) in on or (r, c + 1) in on for r, c in on):
            best = max(best, len(on))
    return best

