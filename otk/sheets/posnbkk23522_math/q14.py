"""ข้อ 14 — the six values sum to 60 (a + b + c = 37), the mode 8 must repeat and the middle pair must average 10: the data are
2, 8, 8, 12, 13, 17, so max + min = 19.

The answer is max + min. ``solve`` enumerates sorted triples; ``check`` enumerates ordered ones."""

from fractions import Fraction

PARAMS = {'fixed': (2, 8, 13), 'mean': 10, 'med': 10, 'mode': 8}
ANSWER = 19
VARIANTS = [{'mean': 11}, {'fixed': (3, 8, 14)}, {'med': 9}]


def solve(fixed=(2, 8, 13), mean=10, med=10, mode=8):
    from collections import Counter
    out = set()
    tot = 6 * mean - sum(fixed)
    for a in range(1, tot):
        for b in range(a, tot):
            c = tot - a - b
            if c < b:
                continue
            d = sorted(list(fixed) + [a, b, c])
            cnt = Counter(d)
            m = max(cnt.values())
            if Fraction(d[2] + d[3], 2) == med and [k for k, v in cnt.items() if v == m] == [mode]:
                out.add(d[0] + d[-1])
    assert len(out) == 1
    return out.pop()


def check(fixed=(2, 8, 13), mean=10, med=10, mode=8):
    out = set()
    tot = 6 * mean - sum(fixed)
    for a in range(1, tot):
        for b in range(1, tot):
            c = tot - a - b
            if c < 1:
                continue
            d = sorted(list(fixed) + [a, b, c])
            counts = {x: d.count(x) for x in d}
            top = [x for x in counts if counts[x] == max(counts.values())]
            if (d[2] + d[3]) / 2 == med and top == [mode]:
                out.add(d[0] + d[-1])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
