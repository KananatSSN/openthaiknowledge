"""ข้อ 29 — 5 + 6 + 6 + 6 and none at 08:00.

``check`` lets the clock run minute by minute; h is the hour of the start."""
PARAMS = {'h': 4}
ANSWER = 23
VARIANTS = [{'h': 5}]


def solve(h=4):
    return sum(min(5, k) + 1 for k in range(h, 8))


def check(h=4):
    count = 0
    for t in range(60 * h, 481):
        s = f'{t // 60:02d}{t % 60:02d}'
        count += int(s[0]) + int(s[1]) == int(s[2]) + int(s[3])
    return count

