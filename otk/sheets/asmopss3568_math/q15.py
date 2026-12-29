"""ข้อ 15 — The mean is 456/12 = 38, the median 38.5 and the mode 40.

``check`` orders the numbers and counts them."""
PARAMS = {'last': 40}
ANSWER = 123
VARIANTS = [{'last': 35}]


def data(last):
    return [40, 43, 30, 35, 38, 35, 54, 40, 33, 29, 39, last]


def solve(last=40):
    d = sorted(data(last))
    v = {1: sum(d) / 12, 2: (d[5] + d[6]) / 2, 3: max(set(d), key=d.count)}
    return int(''.join(str(k) for k in sorted(v, key=v.get)))


def check(last=40):
    d = data(last)
    mean = 30 + sum(x - 30 for x in d) / len(d)
    middle = [x for x in d if sum(y < x for y in d) <= 6 and sum(y > x for y in d) <= 6]
    median = (min(middle) + max(middle)) / 2
    top = max(d.count(x) for x in d)
    modes = {x for x in d if d.count(x) == top}
    assert len(modes) == 1
    rows = sorted([(mean, '1'), (median, '2'), (modes.pop(), '3')])
    return int(''.join(name for _, name in rows))
