"""ข้อ 14 — The lower 10 cm take 2500, the narrow part 1000, and the rest 1250 stands 5 high: 25, which is 5 below the edge.

``check`` fills layer by layer; v is the 4750."""
PARAMS = {'v': 4750}
ANSWER = 5
VARIANTS = [{'v': 5500}]


def solve(v=4750):
    return 10 - (v - 3500) / 250


def check(v=4750):
    level = 0
    while v > 0:
        v -= 10 * (10 if 10 <= level < 20 else 25)
        level += 1
    return 30 - level if v == 0 else None

