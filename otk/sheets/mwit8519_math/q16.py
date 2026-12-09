"""ข้อ 16 — 150 members, 60% women reading 7 books a month and men 2: (90·7 + 60·2)/150 = 5 books.

The answer is the mean. ``check`` lists each member's books.
"""

PARAMS = {"n": 150, "pct": 60, "w": 7, "m": 2}
ANSWER = 5.0
VARIANTS = [{"pct": 30}, {"w": 10, "m": 4}, {"n": 50, "pct": 50}]
TOL = 1e-12


def solve(n=150, pct=60, w=7, m=2):
    return pct / 100 * w + (1 - pct / 100) * m


def check(n=150, pct=60, w=7, m=2):
    women = n * pct // 100
    books = [w] * women + [m] * (n - women)
    return sum(books) / n
