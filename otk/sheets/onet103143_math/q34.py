"""ข้อ 34 — 6 is 0.3 of the data, so there are 20; class 7–11 has 0.2 · 20 = 4, so 2–6 has 11 − 4 = 7 and 12–16 has 3: the greatest is 2–6.

``check`` tries every total and keeps the one that fits the table."""
CLASSES = ('2–6', '7–11', '12–16', '17–21')
PARAMS = {'run2': 11, 'rel2': 0.2, 'run3': 14, 'last': 6, 'rel4': 0.3}
ANSWER = '2–6'
VARIANTS = [{'run2': 9, 'rel2': 0.4}, {'run2': 5, 'rel2': 0.1}]


def solve(run2=11, rel2=0.2, run3=14, last=6, rel4=0.3):
    n = round(last / rel4)
    second = round(rel2 * n)
    freq = (run2 - second, second, run3 - run2, last)
    return CLASSES[freq.index(max(freq))]


def check(run2=11, rel2=0.2, run3=14, last=6, rel4=0.3):
    for first in range(run2 + 1):
        freq = [first, run2 - first, run3 - run2, last]
        n = sum(freq)
        if abs(freq[1] / n - rel2) < 1e-9 and abs(last / n - rel4) < 1e-9:
            return max(zip(freq, CLASSES))[1]
    raise ValueError('no table fits')
