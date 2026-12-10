"""ข้อ 14 — 7, 11, 15, 19 go up by 4: a(n) = 4n + 3 and a(25) = 103.

The answer is a(25). ``check`` keeps adding the difference."""

PARAMS = {'first': (7, 11, 15, 19), 'n': 25}
ANSWER = 103
VARIANTS = [{'n': 10}, {'first': (5, 8, 11, 14)}, {'n': 100}]


def solve(first=(7, 11, 15, 19), n=25):
    d = first[1] - first[0]
    return first[0] + (n - 1) * d


def check(first=(7, 11, 15, 19), n=25):
    seq = list(first)
    while len(seq) < n:
        seq.append(seq[-1] + seq[-1] - seq[-2])
    return seq[n - 1]
