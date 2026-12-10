"""ข้อ 11 — 235, 285, 335, 385, 435 goes up by 50; the 7th is 535 (option 2).

The answer is the k-th term of the arithmetic sequence. ``check`` writes the terms out one by one."""

PARAMS = {'seq': [235, 285, 335, 385, 435], 'k': 7}
ANSWER = 535
VARIANTS = [{'k': 9}, {'seq': [235, 275, 315, 355, 395]}, {'seq': [12, 20, 28, 36, 44], 'k': 10}]


def solve(seq=[235, 285, 335, 385, 435], k=7):
    d = seq[1] - seq[0]
    assert all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1))
    return seq[0] + (k - 1) * d


def check(seq=[235, 285, 335, 385, 435], k=7):
    terms = list(seq)
    while len(terms) < k:
        terms.append(terms[-1] + (terms[-1] - terms[-2]))
    return terms[k - 1]
