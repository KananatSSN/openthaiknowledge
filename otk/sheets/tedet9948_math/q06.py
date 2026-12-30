"""ข้อ 6 — Three students have 80 or more, so the fifth is in 70–80.

``check`` lists the students from the top; r is the rank 5."""
PARAMS = {'r': 5}
ANSWER = 10
VARIANTS = [{'r': 14}]


def solve(r=5):
    for n in (1, 2, 10, 5, 7, 4, 1):
        r -= n
        if r <= 0:
            return n
    return None


def check(r=5):
    bars = {30: 1, 40: 4, 50: 7, 60: 5, 70: 10, 80: 2, 90: 1}
    marks = sorted((low for low, n in bars.items() for _ in range(n)), reverse=True)
    return bars[marks[r - 1]]

