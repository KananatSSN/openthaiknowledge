"""ข้อ 145 — Mean 36.9, median 29.5 + 10 · 12/14 = 38.07, mode 44.5: mean < median < mode.

``check`` rebuilds the marks from the cumulative table; first is the frequency of 40–49."""
PARAMS = {'first': 18}
ANSWER = 'ค่าเฉลี่ยเลขคณิต < มัธยฐาน < ฐานนิยม'
VARIANTS = [{'first': 4}]


def solve(first=18):
    f = {14.5: 3, 24.5: 10, 34.5: 14, 44.5: first, 54.5: 5}
    n = sum(f.values())
    mean = sum(x * k for x, k in f.items()) / n
    below = 0
    for x, k in f.items():
        if below + k >= n / 2:
            median = x - 5 + 10 * (n / 2 - below) / k
            break
        below += k
    mode = max(f, key=f.get)
    return ' < '.join(t for _, t in sorted(((mean, 'ค่าเฉลี่ยเลขคณิต'), (median, 'มัธยฐาน'), (mode, 'ฐานนิยม'))))


def check(first=18):
    above = [5, 5 + first, 19 + first, 29 + first, 32 + first]
    counts = [b - a for a, b in zip([0] + above, above)]
    marks = []
    for k, c in enumerate(counts):
        # each class spread evenly over its width
        marks += [49.5 - 10 * k + 10 * (i + 0.5) / c for i in range(c)]
    marks.sort()
    n = len(marks)
    top = counts.index(max(counts))
    values = {'ค่าเฉลี่ยเลขคณิต': sum(marks) / n, 'มัธยฐาน': (marks[(n - 1) // 2] + marks[n // 2]) / 2, 'ฐานนิยม': 54.5 - 10 * top}
    return ' < '.join(sorted(values, key=values.get))
