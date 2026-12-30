"""ข้อ 14 — The lower part takes 25 · 15 · 8 = 3000; the rest 2550 = 17 · 15 · 10 stands 10 high, 2 below the edge.

``check`` fills layer by layer; v is the 5550."""
PARAMS = {'v': 5550}
ANSWER = 2
VARIANTS = [{'v': 5295}]


def solve(v=5550):
    return 12 - (v - 3000) / 255


def check(v=5550):
    level = 0
    while v > 0:
        v -= 15 * (25 if level < 8 else 7 + 10)
        level += 1
    return 20 - level if v == 0 else None

