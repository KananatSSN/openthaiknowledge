"""ข้อ 25 — 141,120 baht: 141 notes of 1,000, one of 100 and one of 20.

``check`` looks for the smallest number of notes for the rest; p lists the dollars."""
PARAMS = {'p': (100, 100, 2000, 2000)}
ANSWER = 143
VARIANTS = [{'p': (100, 100, 1000, 2000)}]


def solve(p=(100, 100, 2000, 2000)):
    left, notes = sum(p) * 336 // 10, 0
    for v in (1000, 500, 100, 50, 20):
        notes += left // v
        left %= v
    return notes if left == 0 else None


def check(p=(100, 100, 2000, 2000)):
    baht = sum(v * 336 // 10 for v in p)
    rest = baht % 1000 + 1000                 # one thousand may also be changed
    best = {0: 0}
    for s in range(10, rest + 1, 10):
        ways = [best[s - v] + 1 for v in (20, 50, 100, 500, 1000) if s - v in best]
        if ways:
            best[s] = min(ways)
    return baht // 1000 - 1 + best[rest]

