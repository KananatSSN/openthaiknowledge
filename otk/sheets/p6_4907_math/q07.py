"""ข้อ 7 — 8 = 2 × 4, 24 = 4 × 6, 48 = 6 × 8, 80 = 8 × 10, so the next is 10 × 12 = 120 (option 1).

The answer is the next term of 2k(2k + 2) after the given terms. ``check`` extends the differences, which grow by 8."""

PARAMS = {'seq': (8, 24, 48, 80)}
ANSWER = 120
VARIANTS = [{'seq': (8, 24, 48)}, {'seq': (8, 24, 48, 80, 120)}, {'seq': (8, 24)}]


def solve(seq=(8, 24, 48, 80)):
    k = len(seq) + 1
    assert all(seq[i] == (2 * (i + 1)) * (2 * (i + 1) + 2) for i in range(len(seq)))
    return 2 * k * (2 * k + 2)


def check(seq=(8, 24, 48, 80)):
    d = [b - a for a, b in zip(seq, seq[1:])]
    step = 8
    nxt = (d[-1] + step) if d else 16
    return seq[-1] + nxt
