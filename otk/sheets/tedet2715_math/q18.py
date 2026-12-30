"""ข้อ 18 — The first two cards were turned an even number of times, so the last an odd number.

``check`` follows all positions that can occur; n is the number of turns."""
PARAMS = {'n': 15}
ANSWER = 10
VARIANTS = [{'n': 14}]


def solve(n=15):
    return 10 if n % 2 else 4


def check(n=15):
    now = {(4, 10, 4)}
    for _ in range(n):
        now = {p[:i] + (14 - p[i],) + p[i + 1:] for p in now for i in range(3)}
    last = {p[2] for p in now if p[:2] == (4, 10)}
    return last.pop() if len(last) == 1 else None

