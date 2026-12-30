"""ข้อ 2 — P log 2021 = Q log 2564 and R log 2021 = S log 2564, so P/Q = R/S and PS = QR.

The answer is the option letter; ``check`` tries pairs of powers with numbers; same says that the two bases agree."""
from math import log

PARAMS = {'same': False}
ANSWER = 'A'
VARIANTS = [{'same': True}]


def solve(same=False):
    # equal bases mean P = Q and R = S, and then all five hold
    return tuple('ABCDE') if same else 'A'


def check(same=False):
    t = 1 if same else log(2564) / log(2021)
    rules = {'A': lambda p, q, r, s: p * s - q * r, 'B': lambda p, q, r, s: p / s - q / r,
             'C': lambda p, q, r, s: p + s - q - r, 'D': lambda p, q, r, s: p - s - q + r,
             'E': lambda p, q, r, s: p ** s - q ** r}
    pairs = [(q * t, q, s * t, s) for q in (0.5, 1.0, 2.0) for s in (0.5, 1.5, 3.0)]
    good = tuple(k for k, f in rules.items() if all(abs(f(*v)) < 1e-9 for v in pairs))
    return good if len(good) > 1 else good[0]

