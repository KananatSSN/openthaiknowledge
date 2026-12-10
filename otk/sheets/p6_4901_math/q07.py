"""ข้อ 7 — 47, 49, 51, 53, 55 go up by 2 (option 2).

The answer is the common difference. ``check`` checks every gap."""

PARAMS = {'seq': (47, 49, 51, 53, 55)}
ANSWER = 2
VARIANTS = [{'seq': (10, 7, 4, 1)}, {'seq': (3, 8, 13, 18)}, {'seq': (100, 99, 98)}]


def solve(seq=(47, 49, 51, 53, 55)):
    d = seq[1] - seq[0]
    assert all(b - a == d for a, b in zip(seq, seq[1:]))
    return d


def check(seq=(47, 49, 51, 53, 55)):
    gaps = {seq[i + 1] - seq[i] for i in range(len(seq) - 1)}
    return gaps.pop() if len(gaps) == 1 else None
