"""ข้อ 4 — The dots repeat 5, 1, 3.

``check`` takes the printed dots from all dots; w is the row, 0 for an empty block."""
PARAMS = {'w': (5, 1, 3, 5, 1, 3, 5, 1, 0, 5, 1, 0, 0, 1, 0, 0, 1, 0, 5)}
ANSWER = 22
VARIANTS = [{'w': (5, 1, 3, 5, 1, 3, 5, 1, 0, 5, 1, 0, 5, 1, 0, 0, 1, 0, 5)}]


def solve(w=(5, 1, 3, 5, 1, 3, 5, 1, 0, 5, 1, 0, 0, 1, 0, 0, 1, 0, 5)):
    return sum((5, 1, 3)[k % 3] for k, v in enumerate(w) if v == 0)


def check(w=(5, 1, 3, 5, 1, 3, 5, 1, 0, 5, 1, 0, 0, 1, 0, 0, 1, 0, 5)):
    full = ([5, 1, 3] * len(w))[:len(w)]
    assert all(v in (0, a) for v, a in zip(w, full))
    return sum(full) - sum(w)

