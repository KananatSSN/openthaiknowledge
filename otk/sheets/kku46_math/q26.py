"""ข้อ 26 — box plot 20, 30, 45, 75, 80 with a pass mark of 50: the mean is not shown; the range is 60, not 45; the passers' and
failers' spreads cannot be compared from the plot; the median 45 is below 50, so more than half fail (option 4).

The answer is the option that the plot settles as true. ``solve`` reads the five numbers; ``check`` builds a class of 101 scores."""

PARAMS = {'summary': (20, 30, 45, 75, 80), 'pass_mark': 50}
ANSWER = 4
VARIANTS = [{'summary': (20, 30, 45, 65, 65)}, {'pass_mark': 40}, {'summary': (15, 30, 40, 75, 80)}]


def solve(summary=(20, 30, 45, 75, 80), pass_mark=50):
    lo, q1, md, q3, hi = summary
    c = {1: False, 2: hi - lo == 45, 3: False, 4: md < pass_mark}
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(summary=(20, 30, 45, 75, 80), pass_mark=50):
    lo, q1, md, q3, hi = summary
    s = []
    for a, b in ((lo, q1), (q1, md), (md, q3), (q3, hi)):
        s += [a + (b - a) * i / 25 for i in range(25)]
    s.append(hi)
    fail = sum(1 for x in s if x < pass_mark)
    c = {1: False, 2: max(s) - min(s) == 45, 3: False, 4: fail > len(s) - fail}
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
