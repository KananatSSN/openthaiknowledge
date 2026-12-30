"""ข้อ 20 — 6, 7 and 5, so 20 − 12.

``check`` tries all numbers; t is the last 20."""
PARAMS = {'t': 20}
ANSWER = 8
VARIANTS = [{'t': 25}]


def solve(t=20):
    square = 18 // 3
    star = (20 - square) // 2
    heart = 20 // 4
    return t - heart - star


def check(t=20):
    found = {c for s in range(1, 20) for a in range(1, 20) for h in range(1, 20) if s + a + a == 20 and 18 - s - s == s and 20 - h - h == h + h for c in range(1, 30) if h + c + a == t}
    return found.pop() if len(found) == 1 else None

