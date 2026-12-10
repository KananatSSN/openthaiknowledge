"""ข้อ 6 — 73, 68, 63, 58 go down by 5 (option 4).

The answer is the common difference. ``check`` checks every gap."""

PARAMS = {'seq': (73, 68, 63, 58)}
ANSWER = -5
VARIANTS = [{'seq': (3, 6, 9, 12)}, {'seq': (50, 47, 44)}, {'seq': (1, 8, 15, 22)}]


def solve(seq=(73, 68, 63, 58)):
    d = seq[1] - seq[0]
    assert all(b - a == d for a, b in zip(seq, seq[1:]))
    return d


def check(seq=(73, 68, 63, 58)):
    gaps = {seq[i + 1] - seq[i] for i in range(len(seq) - 1)}
    return gaps.pop() if len(gaps) == 1 else None
