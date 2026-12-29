"""ข้อ 2 — 2^(2a − 2b) = 2³, so a − b = 3/2.

``check`` solves for a with several b."""
from math import log

PARAMS = {'v': 8}
ANSWER = 1.5
VARIANTS = [{'v': 64}]


def solve(v=8):
    return log(v, 2) / 2


def check(v=8):
    out = []
    for b in (-1, 0, 2.5):
        a = log(v / 0.5 ** (2 * b)) / log(4)
        out.append(a - b)
    assert max(out) - min(out) < 1e-9
    return out[0]
