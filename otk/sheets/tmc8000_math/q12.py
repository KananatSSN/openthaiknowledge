"""ข้อ 12 — Four neighbouring numbers have the sum 4n + 6, not 2564; with C − I = 4 the numbers are 639, 640, 642, 643 and M − T = 2.

``check`` searches all numbers with the smallest C − I; s is the 2564."""
PARAMS = {'s': 2564}
ANSWER = 2
VARIANTS = [{'s': 2566}]


def solve(s=2564):
    if s % 4 == 2:
        return 1
    # the sum 4n + 10 − j leaves out n + j, j = 1, 2, 3
    j = (10 - s) % 4
    return {1: 1, 2: 2, 3: 1}[j]


def check(s=2564):
    width = 3
    while True:
        found = [m - t for i in range(s // 4 - 10, s // 4 + 1) for c in (i + width,) for t in range(i + 1, c) for m in (s - i - c - t,) if t < m < c]
        if found:
            return min(found)
        width += 1
