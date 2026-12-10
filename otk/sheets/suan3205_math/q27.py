"""ข้อ 27 — each term adds the two before it from the third on (2 + 7 = 9, 9 + 2 = 11, 11 + 9 = 20): next is 31.

The answer is the next term. ``check`` confirms the rule on the printed terms."""

PARAMS = {'seq': (7, 2, 9, 11, 20)}
ANSWER = 31
VARIANTS = [{'seq': (1, 1, 2, 3, 5)}, {'seq': (3, 4, 7, 11, 18)}, {'seq': (5, 5, 10, 15, 25)}]


def solve(seq=(7, 2, 9, 11, 20)):
    return seq[-1] + seq[-2]


def check(seq=(7, 2, 9, 11, 20)):
    assert all(seq[i] == seq[i - 1] + seq[i - 2] for i in range(2, len(seq)))
    s = list(seq)
    s.append(s[-1] + s[-2])
    return s[-1]
