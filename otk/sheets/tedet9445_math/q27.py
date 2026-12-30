"""ข้อ 27 — The longest side is 6, 7 or 8: 1 + 2 + 4.

``check`` tests all lengths; p is the 18."""
PARAMS = {'p': 18}
ANSWER = 7
VARIANTS = [{'p': 20}]


def solve(p=18):
    return sum(c - (p - c + 1) // 2 + 1 for c in range((p + 2) // 3, (p + 1) // 2))


def check(p=18):
    return sum(a + b > p - a - b for a in range(1, p) for b in range(a, p) if p - a - b >= b)

