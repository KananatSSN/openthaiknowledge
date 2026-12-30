"""ข้อ 10 — 3 · 305.

``check`` adds the length of 10 feet; f is the 30 feet."""
PARAMS = {'f': 30}
ANSWER = 915
VARIANTS = [{'f': 20}]


def solve(f=30):
    return f * 305 // 10


def check(f=30):
    total = 0
    for _ in range(f // 10):
        total += 305
    return total

