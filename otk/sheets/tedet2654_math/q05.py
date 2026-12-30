"""ข้อ 5 — 97 · 79 = 7,663.

``check`` tries the digits; p is the 7,663."""
PARAMS = {'p': 7663}
ANSWER = 9
VARIANTS = [{'p': 3154}]


def solve(p=7663):
    found = [a for a in range(1, 10) for b in range(1, a) if (10 * a + b) * (10 * b + a) == p]
    return found[0] if len(found) == 1 else None


def check(p=7663):
    for v in range(11, 100):
        w = int(str(v)[::-1])
        if p % v == 0 and p // v == w and v > w:
            return v // 10
    return None

