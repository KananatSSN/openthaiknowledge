"""ข้อ 1.21 — a single mode needs y = 12 or 15 and the median is 12, so median < mode forces y = 15: the mean is 108/9 = 12.

The answer is the mean. ``check`` tries every y between 12 and 15."""

from fractions import Fraction

PARAMS = {'data': (5, 8, 8, 12, 12, 15, 15, 18)}
ANSWER = 12
VARIANTS = [{'data': (5, 8, 8, 12, 12, 15, 15, 27)}, {'data': (2, 8, 8, 12, 12, 15, 15, 18)}, {'data': (5, 6, 8, 12, 12, 15, 15, 18)}]
NOTE = 'y sits between the fifth and seventh values as printed.'


def solve(data=(5, 8, 8, 12, 12, 15, 15, 18)):
    from collections import Counter
    for y in sorted(set(data)):
        d = sorted(data + (y,))
        c = Counter(d)
        top = max(c.values())
        modes = [k for k, v in c.items() if v == top]
        if len(modes) == 1 and d[len(d) // 2] < modes[0]:
            v = Fraction(sum(d), len(d))
            return int(v) if v.denominator == 1 else float(v)
    return None


def check(data=(5, 8, 8, 12, 12, 15, 15, 18)):
    out = set()
    for y in range(12, 16):
        d = sorted(list(data) + [y])
        counts = {v: d.count(v) for v in d}
        top = max(counts.values())
        modes = [k for k in counts if counts[k] == top]
        if len(modes) == 1 and d[4] < modes[0] and d[5] >= y >= d[3]:
            out.add(sum(d) / len(d))
    v = out.pop() if len(out) == 1 else None
    return v if v is None else (int(v) if v == int(v) else v)
