"""ข้อ 22 — Set 1 does not vary, and set 3 is 10 times set 2, so s₁ = 0 < s₂ < s₃ = 10·s₂.

``check`` computes the standard deviations."""
import statistics

PARAMS = {'times': 10}
ANSWER = 's₁ < s₂ < s₃'
VARIANTS = [{'times': 1}, {'times': 0}, {'times': 5}]
BASE = (3, 3, 3, 3, 5, 7, 7, 7, 7)


def solve(times=10):
    if times == 0:
        return 's₁ = s₃ < s₂'
    return 's₁ < s₂ = s₃' if times == 1 else 's₁ < s₂ < s₃'


def check(times=10):
    s = {'s₁': statistics.stdev([5] * 9), 's₂': statistics.stdev(BASE),
         's₃': statistics.stdev([times * x for x in BASE])}
    order = sorted(s, key=lambda k: (round(s[k], 9), k))
    out = order[0]
    for a, b in zip(order, order[1:]):
        out += (' = ' if abs(s[a] - s[b]) < 1e-9 else ' < ') + b
    return out
