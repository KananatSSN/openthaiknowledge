"""ข้อ 15 — 940, 820, 700, 580 counts down by 120; the 6th is 340 (option 1).

The answer is the k-th term of the arithmetic sequence. ``check`` writes the terms out one by one."""

PARAMS = {'seq': [940, 820, 700, 580], 'k': 6}
ANSWER = 340
VARIANTS = [{'k': 8}, {'seq': [940, 830, 720, 610]}, {'seq': [15, 30, 45, 60], 'k': 9}]


def solve(seq=[940, 820, 700, 580], k=6):
    d = seq[1] - seq[0]
    assert all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1))
    return seq[0] + (k - 1) * d


def check(seq=[940, 820, 700, 580], k=6):
    terms = list(seq)
    while len(terms) < k:
        terms.append(terms[-1] + (terms[-1] - terms[-2]))
    return terms[k - 1]
